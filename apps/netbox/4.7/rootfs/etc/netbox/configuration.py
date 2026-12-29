# NetBox's settings from environment variables; /etc/netbox/extra.py (mounted) is read last and wins.
import os
_e = os.environ.get
_list = lambda k, d='': [x.strip() for x in _e(k, d).split(',') if x.strip()]
_bool = lambda k, d='false': _e(k, d).lower() in ('1', 'true', 'yes', 'on')
ALLOWED_HOSTS = _list('ALLOWED_HOSTS', '*')
CSRF_TRUSTED_ORIGINS = _list('CSRF_TRUSTED_ORIGINS')
DATABASES = {'default': {'ENGINE': 'django.db.backends.postgresql', 'NAME': _e('DB_NAME', 'netbox'), 'USER': _e('DB_USER', 'netbox'), 'PASSWORD': _e('DB_PASSWORD', ''),
                         'HOST': _e('DB_HOST', 'localhost'), 'PORT': _e('DB_PORT', '5432'), 'CONN_MAX_AGE': int(_e('DB_CONN_MAX_AGE', '300')), 'OPTIONS': {'sslmode': _e('DB_SSLMODE', 'prefer')}}}
_redis = {'HOST': _e('REDIS_HOST', 'localhost'), 'PORT': int(_e('REDIS_PORT', '6379')), 'USERNAME': _e('REDIS_USERNAME', ''), 'PASSWORD': _e('REDIS_PASSWORD', ''), 'SSL': _bool('REDIS_SSL')}
REDIS = {'tasks': {**_redis, 'DATABASE': int(_e('REDIS_DATABASE', '0'))}, 'caching': {**_redis, 'DATABASE': int(_e('REDIS_CACHE_DATABASE', '1'))}}
SECRET_KEY = _e('SECRET_KEY', '')
API_TOKEN_PEPPERS = {1: _e('API_TOKEN_PEPPER')} if _e('API_TOKEN_PEPPER') else {}
MEDIA_ROOT = '/var/lib/netbox/media'
REPORTS_ROOT = '/var/lib/netbox/reports'
SCRIPTS_ROOT = '/var/lib/netbox/scripts'
if _e('LOGIN_REQUIRED'): LOGIN_REQUIRED = _bool('LOGIN_REQUIRED')      # NetBox's default: login needed
TIME_ZONE = _e('TIME_ZONE', 'UTC')
METRICS_ENABLED = _bool('METRICS_ENABLED')
CENSUS_REPORTING_ENABLED = False
RELEASE_CHECK_URL = None
for _d in (MEDIA_ROOT, REPORTS_ROOT, SCRIPTS_ROOT):
    try: os.makedirs(_d, exist_ok=True)
    except OSError: pass
if os.path.exists('/etc/netbox/extra.py'):
    exec(compile(open('/etc/netbox/extra.py').read(), '/etc/netbox/extra.py', 'exec'))
