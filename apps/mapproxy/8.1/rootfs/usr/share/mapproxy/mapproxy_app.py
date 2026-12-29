import os
from mapproxy.wsgiapp import make_wsgi_app

application = make_wsgi_app(os.environ['MAPPROXY_CONFIG'])
