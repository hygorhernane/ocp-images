# SPDX-License-Identifier: AGPL-3.0-only
"""Reads the environment and makes the settings file (YAML) that Open edX's own production settings load.

The file lives in memory only (memfd), so passwords never reach a disk. Every variable NAME can also be given as
NAME_FILE, the path of a mounted Secret or ConfigMap.
"""
import base64
import hashlib
import hmac
import json
import os
import re
import socket
from urllib.parse import quote, urlsplit

import yaml

MEDIA_ROOT = os.environ.get("OPENEDX_MEDIA_ROOT", "/var/lib/openedx/media")          # served to browsers under /media
PRIVATE_ROOT = os.environ.get("OPENEDX_PRIVATE_ROOT", "/var/lib/openedx/private")    # never served as plain files
SCRATCH = os.environ.get("OPENEDX_SCRATCH", "/tmp/openedx")
MEILISEARCH_KEY_UID = "6f70656e-6564-4785-a6f7-65646b657931"   # "openedx key" as a version 4 UUID; the first-run job makes the key with it
# Settings that Open edX merges into its defaults instead of replacing them.
MERGED = {"FEATURES", "TRACKING_BACKENDS", "EVENT_TRACKING_BACKENDS", "JWT_AUTH", "MKTG_URL_LINK_MAP", "REST_FRAMEWORK",
          "EVENT_BUS_PRODUCER_CONFIG", "OPEN_EDX_FILTERS_CONFIG", "MFE_CONFIG", "MFE_CONFIG_OVERRIDES", "FRONTEND_SITE_CONFIG"}


class ConfigError(RuntimeError):
    """A setting is missing or wrong; the message says which."""


def env(name, default=None):
    """Value of NAME, or the content of the file named by NAME_FILE. No default: the setting is required."""
    path = os.environ.get(name + "_FILE")
    if path:
        with open(path, encoding="utf-8") as f:
            value = f.read().rstrip("\n")
    else:
        value = os.environ.get(name, "")
    if value:
        return value
    if default is None:
        raise ConfigError(f"set {name} (or {name}_FILE)")
    return default


def flag(name, default=False):
    value = env(name, "true" if default else "false").lower()
    if value not in ("true", "false"):
        raise ConfigError(f"{name} must be true or false")
    return value == "true"


def derived(purpose):
    """A secret for one purpose, made from the main secret key, so there is one value to keep and none left at a default."""
    return hmac.new(env("OPENEDX_SECRET_KEY").encode(), purpose.encode(), hashlib.sha256).hexdigest()


def urls():
    """Public addresses of the learning site, Studio and the newer pages, without a slash at the end."""
    found = {k: env(v).rstrip("/") for k, v in {"lms": "OPENEDX_LMS_URL", "studio": "OPENEDX_STUDIO_URL", "apps": "OPENEDX_APPS_URL"}.items()}
    for k, u in found.items():
        if urlsplit(u).scheme not in ("http", "https") or not urlsplit(u).netloc or urlsplit(u).path:
            raise ConfigError(f"the {k} address must look like https://name.example.org, without a path: {u}")
    if len({urlsplit(u).scheme for u in found.values()}) > 1:
        raise ConfigError("the learning site, Studio and the pages must all use https, or all http")
    return found


def content_policy(addresses):
    """What browsers may load while they show a page: this site, and the servers in OPENEDX_OUTSIDE_HOSTS. So no other company sees the
    visitors, also when the author of a course puts a picture or a video of another site into a text. Links stay links."""
    hosts = [h.strip() for h in env("OPENEDX_OUTSIDE_HOSTS", "").split(",") if h.strip()]
    for host in hosts:
        if not re.fullmatch(r"\*|(https?://)?(\*\.)?[A-Za-z0-9.-]+(:\d+)?", host):
            raise ConfigError(f"OPENEDX_OUTSIDE_HOSTS: {host!r} is not an address like https://www.youtube.com (several with commas; * for all)")
    return " ".join(["default-src 'self'", *addresses.values(), "data: blob: 'unsafe-inline' 'unsafe-eval'", *hosts])


def cookie_domain(addresses):
    """The domain that the sign-in cookies are shared on: the closest parent of the three hosts."""
    chosen = env("OPENEDX_COOKIE_DOMAIN", "")
    hosts = [urlsplit(u).hostname for u in addresses.values()]
    if not chosen:
        parts = [h.split(".")[::-1] for h in hosts]
        common = []
        for labels in zip(*parts):
            if len(set(labels)) > 1:
                break
            common.append(labels[0])
        chosen = ".".join(common[::-1])
    if "." not in chosen or not all(h == chosen or h.endswith("." + chosen) for h in hosts):
        raise ConfigError(f"the three hosts need a common parent domain for the sign-in cookies: {', '.join(hosts)}")
    return chosen


def signing_keys():
    """The RSA key (PEM) that signs access tokens, in the two JSON forms Open edX wants."""
    from cryptography.hazmat.primitives.serialization import load_pem_private_key
    n = load_pem_private_key(env("OPENEDX_JWT_PRIVATE_KEY").encode(), password=None).private_numbers()
    b64 = lambda i: base64.urlsafe_b64encode(i.to_bytes((i.bit_length() + 7) // 8, "big")).rstrip(b"=").decode()
    public = {"kid": "openedx", "kty": "RSA", "n": b64(n.public_numbers.n), "e": b64(n.public_numbers.e)}
    private = {**public, "d": b64(n.d), "p": b64(n.p), "q": b64(n.q), "dp": b64(n.dmp1), "dq": b64(n.dmq1), "qi": b64(n.iqmp)}
    return json.dumps(private), json.dumps({"keys": [public]})


def redis(db):
    user, password = env("OPENEDX_REDIS_USER", ""), env("OPENEDX_REDIS_PASSWORD", "")
    login = f"{quote(user, safe='')}:{quote(password, safe='')}@" if password else ""
    return f"redis://{login}{env('OPENEDX_REDIS_HOST')}:{env('OPENEDX_REDIS_PORT', '6379')}/{db}"


# A server that vanishes (its node is lost) closes no connection. Without these limits the other side waits for it for ever:
# ask after 30 quiet seconds, three times, and give up what is not confirmed after a minute. Names as in socket.TCP_*.
KEEPALIVE = {int(socket.TCP_KEEPIDLE): 30, int(socket.TCP_KEEPINTVL): 10, int(socket.TCP_KEEPCNT): 3, int(socket.TCP_USER_TIMEOUT): 60000}


def caches(variant):
    keep = {"default": {"VERSION": "1"}, "general": {}, "configuration": {}, "ora2-storage": {}, "mongo_metadata_inheritance": {"TIMEOUT": 300},
            "celery": {"TIMEOUT": 7200}, "course_structure_cache": {"TIMEOUT": 604800, "KEY_PREFIX": "course_structure"}}
    where = redis(env("OPENEDX_REDIS_CACHE_DB", "1"))
    out = {k: {"BACKEND": "django_redis.cache.RedisCache", "LOCATION": where, "KEY_PREFIX": k, "OPTIONS": {"SOCKET_CONNECT_TIMEOUT": 3, "SOCKET_TIMEOUT": 5}, **v} for k, v in keep.items()}
    out["staticfiles"] = {"BACKEND": "django.core.cache.backends.locmem.LocMemCache", "LOCATION": f"staticfiles_{variant}", "KEY_PREFIX": variant}
    return out


def database():
    options = {"charset": "utf8mb4", "init_command": "SET sql_mode='STRICT_TRANS_TABLES'"}
    if limit := {"web": 120, "worker": 3600}.get(env("OPENEDX_ROLE", "")):      # seconds for one answer; the setup has no limit
        options.update(connect_timeout=5, read_timeout=limit, write_timeout=limit)
    mode = env("OPENEDX_DB_TLS", "off")
    if mode == "off":
        options["ssl_mode"] = "DISABLED"
    elif mode in ("require", "verify"):
        options["ssl_mode"] = "REQUIRED" if mode == "require" else "VERIFY_IDENTITY"
        if env("OPENEDX_DB_TLS_CA", ""):
            options["ssl"] = {"ca": env("OPENEDX_DB_TLS_CA")}
    else:
        raise ConfigError("OPENEDX_DB_TLS must be off, require or verify")
    return {"default": {"ENGINE": "django.db.backends.mysql", "HOST": env("OPENEDX_DB_HOST"), "PORT": int(env("OPENEDX_DB_PORT", "3306")),
                        "NAME": env("OPENEDX_DB_NAME", "openedx"), "USER": env("OPENEDX_DB_USER", "openedx"), "PASSWORD": env("OPENEDX_DB_PASSWORD"),
                        "ATOMIC_REQUESTS": True, "OPTIONS": options}}


def mongodb():
    out = {"db": env("OPENEDX_MONGODB_NAME", "openedx"), "host": env("OPENEDX_MONGODB_HOST"), "port": int(env("OPENEDX_MONGODB_PORT", "27017")),
           "user": env("OPENEDX_MONGODB_USER", "") or None, "password": env("OPENEDX_MONGODB_PASSWORD", "") or None,
           "authsource": env("OPENEDX_MONGODB_AUTH_DB", "admin"), "replicaSet": env("OPENEDX_MONGODB_REPLICA_SET", "") or None,
           "ssl": flag("OPENEDX_MONGODB_TLS"), "connect": False}   # connect later: every worker process needs its own connection
    if out["ssl"] and env("OPENEDX_MONGODB_TLS_CA", ""):
        out["tlsCAFile"] = env("OPENEDX_MONGODB_TLS_CA")
    return out


def mongo_client():
    """The same server, in the words of pymongo.MongoClient."""
    m = mongodb()
    out = {"host": m["host"], "port": m["port"], "tls": m["ssl"], "replicaSet": m["replicaSet"]}
    if m["user"]:
        out.update(username=m["user"], password=m["password"], authSource=m["authsource"])
    if "tlsCAFile" in m:
        out["tlsCAFile"] = m["tlsCAFile"]
    return out


def mail():
    if not env("OPENEDX_SMTP_HOST", ""):
        return {"EMAIL_BACKEND": "django.core.mail.backends.dummy.EmailBackend"}
    mode = env("OPENEDX_SMTP_SECURITY", "starttls")
    if mode not in ("none", "starttls", "tls"):
        raise ConfigError("OPENEDX_SMTP_SECURITY must be none, starttls or tls")
    return {"EMAIL_BACKEND": "django.core.mail.backends.smtp.EmailBackend", "EMAIL_HOST": env("OPENEDX_SMTP_HOST"), "EMAIL_PORT": int(env("OPENEDX_SMTP_PORT", "587")),
            "EMAIL_USE_TLS": mode == "starttls", "EMAIL_USE_SSL": mode == "tls", "EMAIL_TIMEOUT": 15,
            "EMAIL_HOST_USER": env("OPENEDX_SMTP_USER", ""), "EMAIL_HOST_PASSWORD": env("OPENEDX_SMTP_PASSWORD", "")}


def meilisearch_key():
    """The key that Open edX uses at Meilisearch: as given, or worked out from the master key and the key's fixed name."""
    key = env("OPENEDX_MEILISEARCH_KEY", "")
    return key or hmac.new(env("OPENEDX_MEILISEARCH_MASTER_KEY").encode(), MEILISEARCH_KEY_UID.encode(), hashlib.sha256).hexdigest()


def search_key_uid():
    """ID of the key for Meilisearch: yours, or that of the key that the setup job makes. Empty: Open edX asks Meilisearch."""
    return env("OPENEDX_MEILISEARCH_KEY_UID", "") or ("" if env("OPENEDX_MEILISEARCH_KEY", "") else MEILISEARCH_KEY_UID)


def extra(variant):
    """Settings of the administrator: YAML files with Open edX's own setting names, for both sites and for one of them. Several paths with commas; the last wins."""
    out = {}
    for name in ("OPENEDX_EXTRA_SETTINGS_FILE", f"OPENEDX_EXTRA_SETTINGS_{'LMS' if variant == 'lms' else 'STUDIO'}_FILE"):
        for path in filter(None, os.environ.get(name, "").split(",")):
            if not os.path.exists(path):
                continue
            with open(path, encoding="utf-8") as f:
                more = yaml.safe_load(f) or {}
            if not isinstance(more, dict):
                raise ConfigError(f"{path} must hold setting names and values")
            merge(out, more)
    return out


def merge(into, more):
    for k, v in more.items():
        if k in MERGED and isinstance(v, dict) and isinstance(into.get(k), dict):
            into[k] = {**into[k], **v}
        else:
            into[k] = v
    return into


def tokens(variant):
    """Everything that Open edX's production settings take from their YAML file."""
    u = urls()
    host = {k: urlsplit(v).netloc for k, v in u.items()}
    https = urlsplit(u["lms"]).scheme == "https"
    contact = env("OPENEDX_CONTACT_EMAIL")
    sender = env("OPENEDX_FROM_EMAIL", contact)
    private_jwk, public_jwks = signing_keys()
    issuer, jwt_secret = f"{u['lms']}/oauth2", derived("jwt")
    broker = urlsplit(redis(env("OPENEDX_REDIS_QUEUE_DB", "0")))
    mongo = mongodb()
    out = {
        "SERVICE_VARIANT": variant, "SECRET_KEY": env("OPENEDX_SECRET_KEY"),
        "PLATFORM_NAME": env("OPENEDX_PLATFORM_NAME", "Open edX"), "SITE_NAME": host["lms" if variant == "lms" else "studio"],
        "LANGUAGE_CODE": env("OPENEDX_LANGUAGE", "en"), "HTTPS": "on" if https else "off",
        "LMS_ROOT_URL": u["lms"], "LMS_BASE": host["lms"], "CMS_ROOT_URL": u["studio"], "CMS_BASE": host["studio"],
        "LMS_INTERNAL_ROOT_URL": env("OPENEDX_LMS_INTERNAL_URL", u["lms"]).rstrip("/"),
        "DATABASES": database(), "CACHES": caches(variant), "DJANGO_REDIS_IGNORE_EXCEPTIONS": True,
        "DOC_STORE_CONFIG": mongo,
        "CONTENTSTORE": {"ENGINE": "xmodule.contentstore.mongo.MongoContentStore", "ADDITIONAL_OPTIONS": {}, "DOC_STORE_CONFIG": mongo},
        # The forum is part of the LMS. Its posts are kept in the main database (a flag that the setup job makes); this is for older posts.
        "FORUM_MONGODB_DATABASE": f"{mongo['db']}_forum", "FORUM_MONGODB_CLIENT_PARAMETERS": mongo_client(), "FORUM_SEARCH_BACKEND": "forum.search.meilisearch.MeilisearchBackend",
        "CELERY_BROKER_TRANSPORT": "redis", "CELERY_BROKER_HOSTNAME": f"{broker.hostname}:{broker.port}", "CELERY_BROKER_VHOST": broker.path.lstrip("/"),
        "CELERY_BROKER_TRANSPORT_OPTIONS": {"socket_keepalive": True, "socket_keepalive_options": KEEPALIVE, "socket_connect_timeout": 5},
        # Kept in the database, read from the cache: a cache that is new, full or emptied must not end everybody's sign-in.
        "SESSION_ENGINE": "django.contrib.sessions.backends.cached_db",
        "CELERY_BROKER_USER": broker.username or "", "CELERY_BROKER_PASSWORD": broker.password or "",
        "ALTERNATE_WORKER_QUEUES": "cms" if variant == "lms" else "lms",
        "XQUEUE_INTERFACE": {"url": None, "django_auth": None},
        "MEDIA_ROOT": MEDIA_ROOT + "/", "DATA_DIR": f"{SCRATCH}/data", "GITHUB_REPO_ROOT": f"{SCRATCH}/data", "LOG_DIR": f"{SCRATCH}/logs", "EMAIL_FILE_PATH": f"{SCRATCH}/emails",
        "DJFS": {"type": "osfs", "directory_root": f"{MEDIA_ROOT}/django-pyfs", "url_root": "/media/django-pyfs"},
        "OPENEDX_LEARNING": {"MEDIA": {"BACKEND": "django.core.files.storage.FileSystemStorage", "OPTIONS": {"location": f"{PRIVATE_ROOT}/openedx-learning"}}},
        "ENABLE_COMPREHENSIVE_THEMING": True, "BOOK_URL": "",
        "CONTACT_EMAIL": contact, "CONTACT_MAILING_ADDRESS": env("OPENEDX_CONTACT_ADDRESS", u["lms"]),
        **{k: contact for k in ("DEFAULT_FEEDBACK_EMAIL", "TECH_SUPPORT_EMAIL", "BUGS_EMAIL", "UNIVERSITY_EMAIL", "PRESS_EMAIL", "PAYMENT_SUPPORT_EMAIL", "API_ACCESS_MANAGER_EMAIL")},
        **{k: sender for k in ("DEFAULT_FROM_EMAIL", "SERVER_EMAIL", "BULK_EMAIL_DEFAULT_FROM_EMAIL", "API_ACCESS_FROM_EMAIL", "NOTIFICATIONS_DEFAULT_FROM_EMAIL")},
        "OAUTH_OIDC_ISSUER": issuer,
        "JWT_AUTH": {"JWT_ISSUER": issuer, "JWT_AUDIENCE": "openedx", "JWT_SECRET_KEY": jwt_secret, "JWT_PRIVATE_SIGNING_JWK": private_jwk, "JWT_PUBLIC_SIGNING_JWK_SET": public_jwks,
                     "JWT_ISSUERS": [{"ISSUER": issuer, "AUDIENCE": "openedx", "SECRET_KEY": jwt_secret}]},
        "PROFILE_IMAGE_HASH_SEED": derived("profile-images"), "RETIRED_USER_SALTS": [derived("retired-users")], "COMMENTS_SERVICE_KEY": derived("forum"),
        "ECOMMERCE_API_SIGNING_KEY": derived("ecommerce"), "ENTERPRISE_BACKEND_SERVICE_EDX_OAUTH2_SECRET": derived("enterprise"), "YOUTUBE_API_KEY": env("OPENEDX_YOUTUBE_API_KEY", ""),
        "FEATURES": {"CERTIFICATES_HTML_VIEW": True, "ENABLE_CSMH_EXTENDED": False, "ENABLE_PREREQUISITE_COURSES": True, "MILESTONES_APP": True, "ENABLE_DISCUSSION_SERVICE": True,
                     "ENABLE_CORS_HEADERS": True, "PREVENT_CONCURRENT_LOGINS": False, "ALLOW_PUBLIC_ACCOUNT_CREATION": flag("OPENEDX_REGISTRATION"),
                     "SHOW_REGISTRATION_LINKS": flag("OPENEDX_REGISTRATION"), "SKIP_EMAIL_VERIFICATION": flag("OPENEDX_SKIP_EMAIL_VERIFICATION"),
                     **({"ENABLE_GRADE_DOWNLOADS": True, "ENABLE_MOBILE_REST_API": True, "ENABLE_THIRD_PARTY_AUTH": True, "ENABLE_AUTHN_MICROFRONTEND": True,
                         "ENABLE_CATALOG_MICROFRONTEND": True, "ENABLE_NEW_BULK_EMAIL_EXPERIENCE": True} if variant == "lms" else {"ENABLE_LIBRARY_INDEX": True})},
        **mail(),
    }
    return merge(out, extra(variant))


def prepare(variant):
    """Hands the settings to Open edX's production settings module as a file in memory."""
    data = yaml.safe_dump(tokens(variant)).encode()
    fd = os.memfd_create("openedx-settings")
    os.write(fd, data)
    os.environ["LMS_CFG" if variant == "lms" else "CMS_CFG"] = f"/proc/self/fd/{fd}"
    os.environ["SERVICE_VARIANT"] = variant
    for folder in ("data", "logs", "emails"):
        os.makedirs(f"{SCRATCH}/{folder}", exist_ok=True)
    return fd
