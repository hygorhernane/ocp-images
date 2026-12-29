# Settings of this image. PGADMIN_CONFIG_<NAME> variables (Python values) win over these and over pgAdmin's defaults.
import ast, os
SERVER_MODE = True
DATA_DIR = '/var/lib/pgadmin'
LOG_FILE = '/dev/null'
CONSOLE_LOG_LEVEL = 30
DEFAULT_BINARY_PATHS = {'pg': '/usr/bin'}
UPGRADE_CHECK_ENABLED = False
PROXY_X_HOST_COUNT = 1
PROXY_X_PREFIX_COUNT = 0
for _k, _v in os.environ.items():
    if _k.startswith('PGADMIN_CONFIG_'):
        try: _v = ast.literal_eval(_v)
        except (ValueError, SyntaxError): pass      # plain text without quotes
        globals()[_k[15:]] = _v
