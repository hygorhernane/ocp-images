# SPDX-License-Identifier: AGPL-3.0-only
"""First run and upgrades. Safe to repeat: it creates what is missing and never changes a password that exists."""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

from . import config

WAIT = int(os.environ.get("OPENEDX_SETUP_WAIT", "600"))
SWITCHES = {"completion.enable_completion_tracking": True}
FLAGS = {"learner_home_mfe.enabled": True, "course_home.course_home_mfe_progress_tab": True, "courseware.enable_navigation_sidebar": True, "openresponseassessment.enhanced_staff_grader": True,
         "forum_v2.enable_mysql_backend": True, "discussions.enable_discussions_mfe": True, "discussions.enable_learners_tab_in_discussions_mfe": True, "discussions.enable_moderation_reason_codes": True,
         "discussions.enable_reported_content_email_notifications": True, "discussions.enable_view_mfe_in_iframe": True, "discussions.enable_learners_stats": True}


def say(text):
    print(time.strftime("%H:%M:%S"), text, flush=True)


def meili(method, path, body=None):
    request = urllib.request.Request(config.env("OPENEDX_MEILISEARCH_URL").rstrip("/") + path, method=method, data=json.dumps(body).encode() if body else None,
                                     headers={"Authorization": "Bearer " + config.env("OPENEDX_MEILISEARCH_MASTER_KEY"), "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=10) as answer:   # noqa: S310 (address from the settings)
        return json.load(answer)


def connect():
    import MySQLdb
    d = config.database()["default"]
    return MySQLdb.connect(host=d["HOST"], port=d["PORT"], user=d["USER"], password=d["PASSWORD"], database=d["NAME"], connect_timeout=5, **d["OPTIONS"])


def check_database():
    connect().close()


def prepare_mariadb(connection, call_command):
    """Two mistakes in the packages' steps for MariaDB, which turn UUID columns from char(32) into the type uuid."""
    from django.db.migrations.recorder import MigrationRecorder
    # edx-enterprise 8.0.2: the steps of "blackboard", "canvas" and "integrated_channel" change tables of three other apps, so those go first.
    # And those need the tables of "enterprise", which they do not say either. Django's own two first: every app leaves its permissions there.
    for app in ("contenttypes", "auth", "enterprise", "channel_integration", "blackboard_channel", "canvas_channel"):
        call_command("migrate", app, interactive=False, verbosity=1)
    # edx-submissions: step 0006 changes a column that two of its three tables do not have, and forgets a table. Done here for the columns that exist.
    done = {name for app, name in MigrationRecorder(connection).applied_migrations() if app == "submissions"}
    step = "0006_mariadb_uuid_conversion"
    if step in done:
        return
    if not done & {"0001_squashed_0005_CreateTeamModel", "0005_CreateTeamModel"}:
        call_command("migrate", "submissions", "0001_squashed_0005_CreateTeamModel", interactive=False, verbosity=1)
    with connection.cursor() as c:
        c.execute("SELECT table_name FROM information_schema.columns WHERE table_schema = DATABASE() AND table_name LIKE 'submissions\\_%' AND column_name = 'uuid' AND data_type = 'char'")
        for (table,) in c.fetchall():
            c.execute(f"ALTER TABLE `{table}` MODIFY uuid uuid NOT NULL")
    call_command("migrate", "submissions", step, fake=True, interactive=False, verbosity=1)


def finished(run):
    """Leaves the name of this run (OPENEDX_SETUP_ID) in the database, for the programs that wait for it."""
    db = connect()
    with db.cursor() as c:
        c.execute("CREATE TABLE IF NOT EXISTS openedx_ocp_setup (id TINYINT PRIMARY KEY, run VARCHAR(100) NOT NULL, at DATETIME NOT NULL)")
        c.execute("REPLACE INTO openedx_ocp_setup (id, run, at) VALUES (1, %s, UTC_TIMESTAMP())", (run,))
    db.commit()
    db.close()


def wait_for_setup():
    """For the first container of every other pod: ends when the setup with the same OPENEDX_SETUP_ID has finished."""
    want, end, told = config.env("OPENEDX_SETUP_ID"), time.time() + 3 * WAIT, 0
    while time.time() < end:
        try:
            db = connect()
            with db.cursor() as c:
                c.execute("SELECT run FROM openedx_ocp_setup WHERE id = 1")
                row = c.fetchone()
            db.close()
            have = row[0] if row else ""
            if have == want:
                say("the setup has finished")
                return
            why = "the setup job is still at work"
        except Exception as problem:   # noqa: BLE001 (no database yet, or no table yet)
            why = f"waiting for the setup job ({type(problem).__name__})"
        if time.time() - told > 30:
            say(why)
            told = time.time()
        time.sleep(3)
    sys.exit("the setup job has not finished; its log says why")


def check_mongodb():
    import pymongo
    pymongo.MongoClient(serverSelectionTimeoutMS=5000, **config.mongo_client())[config.mongodb()["db"]].command("ping")


def check_redis():
    import redis
    redis.Redis.from_url(config.redis(config.env("OPENEDX_REDIS_QUEUE_DB", "0")), socket_connect_timeout=5).ping()


def wait():
    end = time.time() + WAIT
    for name, check in (("database", check_database), ("MongoDB", check_mongodb), ("Valkey", check_redis), ("Meilisearch", lambda: meili("GET", "/version"))):
        while True:
            try:
                check()
                say(f"{name} answers")
                break
            except config.ConfigError:
                raise
            except Exception as problem:   # noqa: BLE001 (every client has its own errors)
                if time.time() > end:
                    sys.exit(f"{name} did not answer in {WAIT} seconds: {type(problem).__name__}: {problem}")
                time.sleep(3)


def search_key():
    """The key Open edX works with: only its own indexes. Meilisearch makes the same key again from the same name."""
    if config.env("OPENEDX_MEILISEARCH_KEY", ""):
        return
    uid, prefix = config.MEILISEARCH_KEY_UID, config.env("OPENEDX_MEILISEARCH_PREFIX", "openedx_")
    try:
        meili("GET", f"/keys/{uid}")
    except urllib.error.HTTPError as problem:
        if problem.code != 404:
            raise
        meili("POST", "/keys", {"uid": uid, "name": "Open edX", "description": "Made by the setup job", "actions": ["*"], "indexes": [prefix + "*"], "expiresAt": None})
        say("search key created")


def lms(demo):
    import django
    django.setup()
    from django.conf import settings
    from django.contrib.auth import get_user_model
    from django.contrib.sites.models import Site
    from django.core.management import call_command
    say("LMS: database changes")
    from django.db import connection
    if connection.mysql_is_mariadb:
        prepare_mariadb(connection, call_command)
    call_command("migrate", interactive=False, verbosity=1)
    from search.meilisearch import create_indexes
    create_indexes()
    host = settings.LMS_BASE
    Site.objects.exclude(id=settings.SITE_ID).filter(domain=host).delete()
    Site.objects.update_or_create(id=settings.SITE_ID, defaults={"domain": host, "name": settings.PLATFORM_NAME[:50]})
    User = get_user_model()
    service, created = User.objects.get_or_create(username="studio_service", defaults={"email": "studio-service@service.invalid", "is_active": True})
    if created:
        service.set_unusable_password()
        service.save()
    from .config import derived, env
    call_command("create_dot_application", "studio-sign-in", "studio_service", grant_type="authorization-code", redirect_uris=f"{settings.CMS_ROOT_URL}/complete/edx-oauth2/",
                 client_id=env("OPENEDX_STUDIO_CLIENT_ID", "studio"), client_secret=derived("studio-sign-in"), scopes="user_id", skip_authorization=True, update=True)
    from waffle.models import Flag, Switch
    for name, value in SWITCHES.items():
        Switch.objects.get_or_create(name=name, defaults={"active": value})
    for name, value in FLAGS.items():   # only when they don't exist: what an administrator changed stays
        Flag.objects.get_or_create(name=name, defaults={"everyone": value})
    call_command("populate_retirement_states")
    call_command("load_policies")
    call_command("clearsessions")      # sign-ins that have ended
    call_command("initialize_forum_indices")
    person(User, "OPENEDX_ADMIN", staff=True)
    if demo:
        person(User, "OPENEDX_LEARNER", staff=False)
    say("LMS: ready")


def person(User, prefix, staff):
    from common.djangoapps.student.models import UserProfile
    name = config.env(prefix + "_USER", "")
    if not name:
        return
    user = User.objects.filter(username=name).first()
    if user is None:
        user = User(username=name, email=config.env(prefix + "_EMAIL"), is_active=True, is_staff=staff, is_superuser=staff)
        user.set_password(config.env(prefix + "_PASSWORD"))
        user.save()
        say(f"account {name} created")
    UserProfile.objects.get_or_create(user=user, defaults={"name": name})


def studio(demo):
    import django
    django.setup()
    from django.core.management import call_command
    say("Studio: database changes")
    call_command("migrate", interactive=False, verbosity=1)
    call_command("load_policies")
    if demo:
        from . import demo as course
        course.create(say)
    say("Studio: search indexes")
    call_command("reindex_studio")
    call_command("reindex_course", active=True)
    say("Studio: ready")


def main(args):
    demo = "--demo" in args
    step = next((a for a in args if a in ("lms", "cms")), None)
    if step:   # one site for each process: the two have different settings
        (lms if step == "lms" else studio)(demo)
        return
    wait()
    search_key()
    for name in ("lms", "cms"):
        environment = {**os.environ, "SERVICE_VARIANT": name, "DJANGO_SETTINGS_MODULE": f"{name}.envs.ocp"}
        code = subprocess.run([sys.executable, "-m", "openedx_ocp.run", "setup", name, *(["--demo"] if demo else [])], env=environment, cwd="/opt/openedx/platform", check=False).returncode
        if code:
            sys.exit(code)
    finished(os.environ.get("OPENEDX_SETUP_ID", "by-hand"))
    say("setup finished")
