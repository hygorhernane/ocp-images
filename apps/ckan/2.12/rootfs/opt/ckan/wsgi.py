# WSGI entry point for uWSGI, as in CKAN's own wsgi.py: the config file comes from CKAN_INI.
import os
from logging.config import fileConfig
from ckan.cli import CKANConfigLoader
from ckan.config.middleware import make_app

config_path = os.environ["CKAN_INI"]
fileConfig(config_path)
application = make_app(CKANConfigLoader(config_path).get_config())
