# SPDX-License-Identifier: AGPL-3.0-only
"""The settings that can't go through Open edX's settings file, because its production module sets or builds on them itself."""
import os
from urllib.parse import urlsplit

import codejail.jail_code
from openedx.core.lib.features_setting_proxy import FeaturesProxy

from . import config

# Path of each page set at the pages' address, and the settings that point to it.
PAGES = {
    "authn": {"AUTHN_MICROFRONTEND_URL": "/authn"},
    "account": {"ACCOUNT_MICROFRONTEND_URL": "/account/"},
    "profile": {"PROFILE_MICROFRONTEND_URL": "/profile/u/"},
    "learner-dashboard": {"LEARNER_HOME_MICROFRONTEND_URL": "/learner-dashboard/"},
    "learning": {"LEARNING_MICROFRONTEND_URL": "/learning"},
    "discussions": {"DISCUSSIONS_MICROFRONTEND_URL": "/discussions"},
    "authoring": {"COURSE_AUTHORING_MICROFRONTEND_URL": "/authoring"},
    "gradebook": {"WRITABLE_GRADEBOOK_URL": "/gradebook"},
    "ora-grading": {"ORA_GRADING_MICROFRONTEND_URL": "/ora-grading"},
    "communications": {"COMMUNICATIONS_MICROFRONTEND_URL": "/communications"},
    "admin-console": {"ADMIN_CONSOLE_MICROFRONTEND_URL": "/admin-console"},
    "catalog": {"CATALOG_MICROFRONTEND_URL": "/catalog"},
    "instructor-dashboard": {"INSTRUCTOR_MICROFRONTEND_URL": "/instructor-dashboard"},
}


def common(s):
    """Settings of both sites. s is the namespace of the settings module."""
    u = config.urls()
    s["FEATURES"] = FeaturesProxy(s)   # switches are plain settings now; keep the old FEATURES[...] way working on this module
    https = u["lms"].startswith("https")
    stores = s["MODULESTORE"]["default"]["OPTIONS"]["stores"]
    for store in stores:
        store["DOC_STORE_CONFIG"] = {**store.get("DOC_STORE_CONFIG", {}), **s["DOC_STORE_CONFIG"]}
        store["OPTIONS"]["fs_root"] = s["DATA_DIR"]

    # Student history in a second database is an extra of very large sites; without it the app would ask for that database.
    history = "lms.djangoapps.coursewarehistoryextended"
    if history in s["INSTALLED_APPS"]:
        s["INSTALLED_APPS"].remove(history)
    s["INSTALLED_APPS"].append("openedx_ocp.apps.OpenedxOcp")
    s["DATABASE_ROUTERS"] = [r for r in s["DATABASE_ROUTERS"] if "StudentModuleHistoryExtendedRouter" not in r]
    s["SITE_ID"] = 2   # 1 is Django's example.com; the first-run job makes site 2 for this address

    # Search.
    s.update(SEARCH_ENGINE="search.meilisearch.MeilisearchEngine", MEILISEARCH_ENABLED=True, MEILISEARCH_URL=config.env("OPENEDX_MEILISEARCH_URL"),
             MEILISEARCH_PUBLIC_URL=u["apps"] + "/meilisearch", MEILISEARCH_INDEX_PREFIX=config.env("OPENEDX_MEILISEARCH_PREFIX", "openedx_"),
             MEILISEARCH_API_KEY=config.meilisearch_key(), MEILISEARCH_MASTER_KEY="")

    # Nothing from other companies: browsers may only load from this site and from the servers the administrator names. The build has
    # put local copies in place (external.txt); here are the addresses that are settings. No usage report to the Open edX project.
    s["CSP_STATIC_ENFORCE"] = config.content_policy(u)
    s["FOOTER_OPENEDX_LOGO_IMAGE"] = "/static/images/openedx-logo-tag.png"
    swagger = "/static/drf-yasg/swagger-ui-dist"
    s.setdefault("SWAGGER_SETTINGS", {})["VALIDATOR_URL"] = None
    s.setdefault("SPECTACULAR_SETTINGS", {}).update(SWAGGER_UI_DIST=swagger, SWAGGER_UI_FAVICON_HREF=swagger + "/favicon-32x32.png")
    s["SURVEY_REPORT_ENABLE"] = False

    # Uploads. Grade reports, learners' answers, course exports and the structure of courses (also of those not open yet) stay out of /media.
    media, private = config.MEDIA_ROOT + "/", config.PRIVATE_ROOT
    for name in ("VIDEO_IMAGE_SETTINGS", "VIDEO_TRANSCRIPTS_SETTINGS"):
        s[name]["STORAGE_KWARGS"] = {"location": media}
    s["PROFILE_IMAGE_BACKEND"]["options"].update(location=media + "profile-images/", base_url="/media/profile-images/")
    s["GRADES_DOWNLOAD"] = {"STORAGE_CLASS": "openedx_ocp.storage.ReportStorage", "STORAGE_KWARGS": {}, "STORAGE_TYPE": ""}
    s["BLOCK_STRUCTURES_SETTINGS"].update(STORAGE_CLASS="django.core.files.storage.FileSystemStorage", STORAGE_KWARGS={"location": f"{private}/structures"})
    s.update(ORA2_FILEUPLOAD_BACKEND="filesystem", ORA2_FILEUPLOAD_ROOT=f"{private}/ora2", ORA2_FILEUPLOAD_CACHE_NAME="ora2-storage", FILE_UPLOAD_STORAGE_BUCKET_NAME="uploads")

    # Python written by course authors runs only in a sandbox that a container can't offer, so it is off.
    codejail.jail_code.configure("python", "/nonexistent/python", user=None)
    s["CODE_JAIL"] = {"python_bin": "/nonexistent/python", "user": None}

    # Cookies. Only the sign-in tokens are shared with the pages; the session stays on its own host.
    s.update(SHARED_COOKIE_DOMAIN=config.cookie_domain(u), SESSION_COOKIE_DOMAIN=None, SESSION_COOKIE_SECURE=https, CSRF_COOKIE_SECURE=https,
             SESSION_COOKIE_SAMESITE="None" if https else "Lax", X_FRAME_OPTIONS="SAMEORIGIN")
    s.update(CORS_ALLOW_CREDENTIALS=True, CORS_ORIGIN_ALLOW_ALL=False, CORS_ALLOW_INSECURE=not https, CORS_ORIGIN_WHITELIST=list(u.values()), CSRF_TRUSTED_ORIGINS=list(u.values()))
    s["LOGIN_REDIRECT_WHITELIST"] = list(s["LOGIN_REDIRECT_WHITELIST"]) + [urlsplit(v).netloc for v in u.values()]
    s["ALLOWED_HOSTS"] = [urlsplit(u["lms" if s["SERVICE_VARIANT"] == "lms" else "studio"]).hostname, *config.env("OPENEDX_INTERNAL_HOSTS", "localhost").split(",")]

    # Mail goes through Django, not through a commercial service.
    s.update(ACE_ENABLED_CHANNELS=["django_email"], ACE_CHANNEL_DEFAULT_EMAIL="django_email", ACE_CHANNEL_TRANSACTIONAL_EMAIL="django_email")

    # Everything to the container's log. Learners' activity (the tracking log) is personal data: only when asked for.
    log = s["LOGGING"]
    log["handlers"]["local"] = {"class": "logging.NullHandler"}
    log["handlers"]["tracking"] = {"class": "logging.StreamHandler", "stream": "ext://sys.stdout", "formatter": "raw"} if config.flag("OPENEDX_TRACKING_LOG") else {"class": "logging.NullHandler"}
    log["handlers"]["console"]["level"] = config.env("OPENEDX_LOG_LEVEL", "INFO")
    log["loggers"][""]["handlers"] = ["console"]
    log["loggers"]["django.request"]["handlers"] = []
    log["loggers"].setdefault("django.security.DisallowedHost", {"handlers": [], "level": "CRITICAL", "propagate": False})

    for names in PAGES.values():
        for name, path in names.items():
            s[name] = u["apps"] + path
    for folder in (config.MEDIA_ROOT, f"{private}/grades", f"{private}/ora2", f"{private}/tasks"):
        if os.access(os.path.dirname(folder.rstrip("/")), os.W_OK) or os.path.isdir(os.path.dirname(folder)):
            try:
                os.makedirs(folder, exist_ok=True)
            except OSError:
                pass   # a process that has no storage mounted, such as a command that only reads settings


    if os.environ.get("OPENEDX_ROLE") == "worker":
        from celery.signals import heartbeat_sent
        heartbeat_sent.connect(beat)


def beat(**_):
    """Leaves a mark for the worker's health check (openedx alive)."""
    with open(f"{config.SCRATCH}/worker-beat", "w", encoding="utf-8"):
        pass


def lms(s):
    common(s)
    u = config.urls()
    host = urlsplit(u["apps"]).netloc
    s["AUTHN_MICROFRONTEND_DOMAIN"] = f"{host}/authn"
    s["DISCUSSIONS_MFE_FEEDBACK_URL"] = None
    s["IDA_LOGOUT_URI_LIST"] = [*s["IDA_LOGOUT_URI_LIST"], u["studio"] + "/logout/"]
    s["REGISTRATION_EXTRA_FIELDS"].update(terms_of_service="hidden", honor_code="hidden")
    s["COURSE_CATALOG_VISIBILITY_PERMISSION"], s["COURSE_ABOUT_VISIBILITY_PERMISSION"] = "see_in_catalog", "see_about_page"
    s.update(ENABLE_COURSE_DISCOVERY=True, ENABLE_COURSEWARE_SEARCH=True, ENABLE_DASHBOARD_SEARCH=True, SEARCH_SKIP_ENROLLMENT_START_DATE_FILTERING=True, SEARCH_SKIP_SHOW_IN_CATALOG_FILTERING=False)
    # Studio asks the LMS for tokens inside the cluster, over plain HTTP. Browsers only ever see the public address.
    s["OAUTH_ENFORCE_SECURE"] = False
    s.update(DEFAULT_EMAIL_LOGO_URL=u["lms"] + "/theming/asset/images/logo.png", BULK_EMAIL_SEND_USING_EDX_ACE=True, ENABLE_FOOTER_MOBILE_APP_LINKS=False, MOBILE_STORE_ACE_URLS={}, SOCIAL_MEDIA_FOOTER_ACE_URLS={})
    s["ACE_ROUTING_KEY"] = "edx.lms.core.default"
    s["ORA_WORKFLOW_UPDATE_ROUTING_KEY"] = "edx.lms.core.default"
    s["MIDDLEWARE"] = [*s["MIDDLEWARE"], "openedx_ocp.reports.CourseReports"]
    pages(s, u)
    finish(s, "lms")


def studio(s):
    common(s)
    u = config.urls()
    s["STUDIO_NAME"] = f"{s['PLATFORM_NAME']} Studio"
    s.update(SOCIAL_AUTH_EDX_OAUTH2_KEY=config.env("OPENEDX_STUDIO_CLIENT_ID", "studio"), SOCIAL_AUTH_EDX_OAUTH2_SECRET=config.derived("studio-sign-in"),
             SOCIAL_AUTH_EDX_OAUTH2_URL_ROOT=s["LMS_INTERNAL_ROOT_URL"], SOCIAL_AUTH_EDX_OAUTH2_PUBLIC_URL_ROOT=u["lms"], SOCIAL_AUTH_REDIRECT_IS_HTTPS=u["lms"].startswith("https"))
    s.update(SESSION_COOKIE_NAME="studio_session_id", FRONTEND_LOGIN_URL=u["lms"] + "/login", FRONTEND_REGISTER_URL=u["lms"] + "/register", ENABLE_COURSEWARE_INDEX=True)
    s["MAX_ASSET_UPLOAD_FILE_SIZE_IN_MB"] = int(config.env("OPENEDX_MAX_UPLOAD_MB", "100"))
    # Exports hold whole courses with their answers.
    s["COURSE_IMPORT_EXPORT_STORAGE"] = s["USER_TASKS_ARTIFACT_STORAGE"] = "openedx_ocp.storage.TaskStorage"
    finish(s, "cms")


def pages(s, u):
    """What the newer pages ask the LMS for when they start (/api/mfe_config and /api/frontend_site_config)."""
    apps, at = u["apps"], lambda name: u["apps"] + next(iter(PAGES[name].values()))
    logo = u["lms"] + "/theming/asset/images/logo.png"
    s.update(ENABLE_MFE_CONFIG_API=True, MFE_CONFIG_API_CACHE_TIMEOUT=1)
    s["MFE_CONFIG"] = {
        "SITE_NAME": s["PLATFORM_NAME"], "BASE_URL": urlsplit(apps).netloc, "LMS_BASE_URL": u["lms"], "STUDIO_BASE_URL": u["studio"], "MARKETING_SITE_BASE_URL": u["lms"],
        "LOGIN_URL": u["lms"] + "/login", "LOGOUT_URL": u["lms"] + "/logout", "REFRESH_ACCESS_TOKEN_ENDPOINT": u["lms"] + "/login_refresh", "CSRF_TOKEN_API_PATH": "/csrf/api/v1/token",
        "LOGO_URL": logo, "LOGO_WHITE_URL": logo, "LOGO_TRADEMARK_URL": logo, "FAVICON_URL": u["lms"] + "/favicon.ico",
        "ACCESS_TOKEN_COOKIE_NAME": s["JWT_AUTH"]["JWT_AUTH_COOKIE_HEADER_PAYLOAD"], "USER_INFO_COOKIE_NAME": "user-info", "LANGUAGE_PREFERENCE_COOKIE_NAME": s["LANGUAGE_COOKIE_NAME"],
        "INFO_EMAIL": s["CONTACT_EMAIL"], "PASSWORD_RESET_SUPPORT_LINK": "mailto:" + s["CONTACT_EMAIL"], "CREDENTIALS_BASE_URL": "", "DISCOVERY_API_BASE_URL": "",
        "ACCOUNT_SETTINGS_URL": at("account"), "ACCOUNT_PROFILE_URL": apps + "/profile", "LEARNING_BASE_URL": at("learning"), "DISCUSSIONS_MFE_BASE_URL": at("discussions"),
        "COURSE_AUTHORING_MICROFRONTEND_URL": at("authoring"), "ADMIN_CONSOLE_URL": at("admin-console"), "DISABLE_ENTERPRISE_LOGIN": True, "SCHEDULE_EMAIL_SECTION": True,
        **{k: "true" for k in ("ENABLE_ASSETS_PAGE", "ENABLE_HOME_PAGE_COURSE_API_V2", "ENABLE_PROGRESS_GRAPH_SETTINGS", "ENABLE_TAGGING_TAXONOMY_PAGES", "ENABLE_UNIT_PAGE", "MEILISEARCH_ENABLED")},
        "SHOW_REGISTRATION_LINKS": s["SHOW_REGISTRATION_LINKS"], "ALLOW_PUBLIC_ACCOUNT_CREATION": s["ALLOW_PUBLIC_ACCOUNT_CREATION"],
    }
    role = "org.openedx.frontend.role."
    s["FRONTEND_SITE_CONFIG"] = {
        "siteName": s["PLATFORM_NAME"], "baseUrl": apps, "lmsBaseUrl": u["lms"], "cmsBaseUrl": u["studio"], "loginUrl": u["lms"] + "/login", "logoutUrl": u["lms"] + "/logout",
        "externalRoutes": [{"role": role + "logout", "url": u["lms"] + "/logout"}, {"role": role + "account", "url": at("account")}, {"role": role + "profile", "url": apps + "/profile/"}],
        "commonAppConfig": {"DISABLE_ENTERPRISE_LOGIN": True},
    }


def finish(s, variant):
    """The administrator's own settings win over everything above."""
    more = config.extra(variant)
    if "FEATURES" in more:
        s.update(more.pop("FEATURES"))
    for k in ("JWT_AUTH", "REST_FRAMEWORK", "MKTG_URL_LINK_MAP", "TRACKING_BACKENDS", "EVENT_TRACKING_BACKENDS", "EVENT_BUS_PRODUCER_CONFIG", "OPEN_EDX_FILTERS_CONFIG"):
        more.pop(k, None)   # Open edX's production module has merged these already
    config.merge(s, more)
