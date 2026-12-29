# Superset settings for containers, read from environment variables. Any variable NAME can be given as NAME_FILE
# (the path of a mounted Secret) instead. Mount your own file over this one, or set SUPERSET_CONFIG_PATH, to change more.
import os


def env(name, default=None):
    path = os.environ.get(name + "_FILE")
    if path:
        with open(path) as f:
            return f.read().strip()
    return os.environ.get(name, default)


SECRET_KEY = env("SUPERSET_SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("Set SUPERSET_SECRET_KEY (or SUPERSET_SECRET_KEY_FILE)")

# Metadata database, e.g. postgresql+psycopg2://superset:pass@superset-db:5432/superset
SQLALCHEMY_DATABASE_URI = env("SUPERSET_DATABASE_URI", "sqlite:////var/lib/superset/superset.db")
DATA_DIR = env("SUPERSET_HOME", "/var/lib/superset")

# Behind the OpenShift router: trust X-Forwarded-* so redirects and cookies use https.
ENABLE_PROXY_FIX = True
SESSION_COOKIE_SECURE = env("SUPERSET_COOKIE_SECURE", "true").lower() == "true"
SESSION_COOKIE_SAMESITE = "Lax"

# Optional Redis (Valkey) for caches and Celery; without it Superset uses per-process caches.
REDIS_URL = env("SUPERSET_REDIS_URL")
if REDIS_URL:
    CACHE_CONFIG = {"CACHE_TYPE": "RedisCache", "CACHE_DEFAULT_TIMEOUT": 300, "CACHE_KEY_PREFIX": "superset_", "CACHE_REDIS_URL": REDIS_URL}
    DATA_CACHE_CONFIG = {**CACHE_CONFIG, "CACHE_KEY_PREFIX": "superset_data_"}
    FILTER_STATE_CACHE_CONFIG = {**CACHE_CONFIG, "CACHE_KEY_PREFIX": "superset_filter_"}
    EXPLORE_FORM_DATA_CACHE_CONFIG = {**CACHE_CONFIG, "CACHE_KEY_PREFIX": "superset_explore_"}

    class CeleryConfig:
        broker_url = REDIS_URL
        result_backend = REDIS_URL
        imports = ("superset.sql_lab", "superset.tasks.scheduler")
        worker_prefetch_multiplier = 1
        task_acks_late = False

    CELERY_CONFIG = CeleryConfig

FEATURE_FLAGS = {"ALERT_REPORTS": False}
