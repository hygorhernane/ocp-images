"""Entry point of the plone image: writes zope.conf from environment variables, then starts Plone or one of its tools.

python -m plone_image start | create-site | upgrade | pack | addzopeuser <name> <password> | run <script> [args] | <any program>
"""
import logging
import os
import signal
import sys
import threading
import time

INSTANCE = '/opt/plone/instance'
WORK = '/tmp/plone'
CONF = f'{WORK}/zope.conf'
log = logging.getLogger('plone_image')


def env(name, default=''):
    """The variable, or the content of the file that <name>_FILE points to."""
    path = os.environ.get(f'{name}_FILE')
    if path:
        with open(path) as f:
            return f.read().strip()
    return os.environ.get(name, default)


def truth(name, default='false'):
    return env(name, default).lower() in ('1', 'true', 'yes', 'on')


def quoted(value):
    return str(value).replace('$', '$$')   # $ starts a variable in Zope's configuration files


def storage():
    """The database: PostgreSQL when PGHOST or RELSTORAGE_DSN is set, a ZEO server with ZEO_ADDRESS, files otherwise."""
    if env('RELSTORAGE_DSN') or env('PGHOST'):
        if env('PGPASSWORD_FILE'):
            os.environ['PGPASSWORD'] = env('PGPASSWORD')   # read by the PostgreSQL library itself, like the other PG* variables
        return f"""
    %import relstorage
    <relstorage>
        keep-history {env('RELSTORAGE_KEEP_HISTORY', 'true')}
        commit-lock-timeout {env('RELSTORAGE_COMMIT_LOCK_TIMEOUT', '30')}
        cache-local-mb {env('RELSTORAGE_CACHE_LOCAL_MB', '32')}
        blob-dir {env('RELSTORAGE_BLOB_DIR', f'{WORK}/blobs')}
        shared-blob-dir {env('RELSTORAGE_SHARED_BLOB_DIR', 'false')}
        blob-cache-size {env('RELSTORAGE_BLOB_CACHE_SIZE', '512mb')}
        <postgresql>
            driver psycopg2
            dsn {quoted(env('RELSTORAGE_DSN') or 'application_name=' + env('PGAPPNAME', 'plone'))}
        </postgresql>
    </relstorage>"""
    if env('ZEO_ADDRESS'):
        return f"""
    <zeoclient>
        server {env('ZEO_ADDRESS')}
        storage {env('ZEO_STORAGE', '1')}
        cache-size {env('ZEO_CLIENT_CACHE_SIZE', '128MB')}
        blob-dir {env('ZEO_BLOB_DIR', f'{WORK}/blobs')}
        shared-blob-dir {env('ZEO_SHARED_BLOB_DIR', 'off')}
    </zeoclient>"""
    data = '/var/lib/plone'
    os.makedirs(f'{data}/filestorage', exist_ok=True)
    os.makedirs(f'{data}/blobstorage', mode=0o700, exist_ok=True)
    return f"""
    <blobstorage>
        blob-dir {data}/blobstorage
        <filestorage>
            path {data}/filestorage/Data.fs
        </filestorage>
    </blobstorage>"""


def configure():
    os.makedirs(f'{WORK}/client', exist_ok=True)
    os.makedirs(f'{WORK}/chameleon', exist_ok=True)
    os.environ.setdefault('CHAMELEON_CACHE', f'{WORK}/chameleon')
    extra = ''
    if os.path.exists('/etc/plone/zope-extra.conf'):   # your own lines
        extra = '%include /etc/plone/zope-extra.conf'
    text = f"""instancehome {INSTANCE}
clienthome {WORK}/client
debug-mode off
security-policy-implementation C
verbose-security off
default-zpublisher-encoding utf-8
<dos_protection>
    form-memory-limit {env('ZOPE_FORM_MEMORY_LIMIT', '4MB')}
    form-disk-limit {env('ZOPE_FORM_DISK_LIMIT', '1GB')}
    form-memfile-limit {env('ZOPE_FORM_MEMFILE_LIMIT', '4KB')}
</dos_protection>
<zodb_db main>
    cache-size {env('ZODB_CACHE_SIZE', '50000')}
    pool-size {max(7, int(env('THREADS', '2')) + 3)}
    mount-point /{storage()}
</zodb_db>
{extra}
"""
    fd = os.open(CONF, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as f:
        f.write(text)
    logging.basicConfig(level=env('LOG_LEVEL', 'INFO').upper(), stream=sys.stderr, format='%(asctime)s %(levelname)s %(name)s: %(message)s')
    logging.getLogger('waitress.queue').setLevel(logging.ERROR)
    return CONF


def wsgi():
    """Plone as a WSGI application."""
    from Zope2.Startup.run import make_wsgi_app
    from ZPublisher.httpexceptions import HTTPExceptionHandler
    return HTTPExceptionHandler(make_wsgi_app({}, configure()))


def access_log(app):
    out = logging.getLogger('access')
    out.propagate = False
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter('%(message)s'))
    out.addHandler(handler)

    def logged(environ, start_response):
        begin = time.monotonic()
        path = environ.get('PATH_INFO', '')

        def start(status, headers, *more):
            if path != '/ok':
                size = next((v for k, v in headers if k.lower() == 'content-length'), '-')
                out.info('%s "%s %s" %s %s %.3f', environ.get('HTTP_X_FORWARDED_FOR') or environ.get('REMOTE_ADDR', '-'), environ.get('REQUEST_METHOD'), path, status[:3], size, time.monotonic() - begin)
            return start_response(status, headers, *more)
        return app(environ, start)
    return logged


def serve(app, port=None):
    """Serves until SIGTERM, then finishes the requests that are being served (at most STOP_SECONDS)."""
    from waitress.server import create_server
    port = port or int(env('PORT', '8080'))
    if truth('ACCESS_LOG', 'true'):
        app = access_log(app)
    server = create_server(app, host='0.0.0.0', port=port, threads=int(env('THREADS', '2')), ident=None, clear_untrusted_proxy_headers=False,
                           max_request_body_size=int(env('MAX_REQUEST_MB', '1024')) * 1024 * 1024, channel_timeout=int(env('CHANNEL_TIMEOUT', '120')))
    work = server.task_dispatcher

    def drain():
        end, quiet = time.monotonic() + float(env('STOP_SECONDS', '60')), 0
        while time.monotonic() < end and quiet < 5:   # half a second without work: the last answers are sent
            quiet = 0 if work.queue or work.active_count else quiet + 1
            time.sleep(0.1)
        os.kill(os.getpid(), signal.SIGINT)

    signal.signal(signal.SIGTERM, lambda *_: threading.Thread(target=drain, daemon=True).start())
    log.info('Plone answers on port %s with %s threads', port, env('THREADS', '2'))
    server.run()


def database():
    """Zope's root object with a request, as the system user, for scripts. End with transaction.commit()."""
    import Zope2
    from AccessControl.SecurityManagement import newSecurityManager
    from AccessControl.users import system
    from Testing.makerequest import makerequest
    from Zope2.Startup.run import make_wsgi_app
    from zope.globalrequest import setRequest
    make_wsgi_app({}, configure())
    app = makerequest(Zope2.app())
    app.REQUEST['PARENTS'] = [app]
    app.REQUEST.environ['REQUEST_METHOD'] = 'POST'   # Plone's upgrade only answers to POST
    app.REQUEST.method = 'POST'
    setRequest(app.REQUEST)
    newSecurityManager(None, system)
    for name in ('GenericSetup.componentregistry', 'Products.MimetypesRegistry.MimeTypesRegistry', 'PIL'):
        logging.getLogger(name).setLevel(logging.ERROR)
    return app


def create_site(app, answers, distribution, username, password, email='', fullname=''):
    """A new site, and its administrator as a normal member of the site. Not committed here."""
    from AccessControl.SecurityManagement import newSecurityManager
    from AccessControl.users import UnrestrictedUser
    from plone.distribution.api import site as sites
    owner = UnrestrictedUser(username, '', ['Manager'], []).__of__(app.acl_users)   # so that the first pages belong to the administrator
    newSecurityManager(None, owner)
    site = sites._create_site(context=app, distribution_name=distribution, answers=answers)
    if answers.get('setup_content'):   # the example front page brings a title and a description of its own
        site.title, site.description = answers['title'], answers.get('description') or ''
        site.reindexObject(idxs=['Title', 'sortable_title', 'Description', 'SearchableText'])
    registration = site.portal_registration
    registration.addMember(username, password, ['Manager', 'Member'], properties={'username': username, 'email': email, 'fullname': fullname or username})
    member = site.acl_users.getUserById(username)
    site.changeOwnership(member)
    newSecurityManager(None, member)
    return site


def addons_to_upgrade(site):
    from Products.CMFPlone.utils import get_installer
    from zope.globalrequest import getRequest
    installer = get_installer(site, getRequest())
    for product in sorted({p.partition(':')[0] for p in site.portal_setup.listProfilesWithUpgrades()}):
        if product != 'Products.CMFPlone' and installer.is_product_installed(product):
            info = installer.upgrade_info(product)
            if info and info.get('required'):
                yield installer, product, info


def pending(site):
    """Has the code changes to make in the content of this site?"""
    return site.portal_migration.needUpgrading() or any(True for _ in addons_to_upgrade(site))


def upgrade_site(site):
    """Plone's own migration, then the upgrades of the installed add-ons. Not committed here."""
    tool = site.portal_migration
    if tool.needUpgrading():
        before = tool.getInstanceVersion()
        tool.upgrade(swallow_errors=False)
        if tool.needUpgrading():
            raise RuntimeError(f'the migration stopped at {tool.getInstanceVersion()}, not {tool.getFileSystemVersion()}')
        log.info('site %s: from %s to %s', site.getId(), before, tool.getInstanceVersion())
    for installer, product, info in list(addons_to_upgrade(site)):
        log.info('add-on %s: from %s to %s', product, info['installedVersion'], info['newVersion'])
        if not installer.upgrade_product(product):
            raise RuntimeError(f'the add-on {product} could not be upgraded')


def main(args):
    import transaction
    command, rest = (args or ['start'])[0], args[1:]
    if command == 'start':
        if truth('CREATE_SITE'):   # to try Plone; in a cluster the site is made once, by a Job
            import subprocess
            if subprocess.run([sys.executable, '-m', 'plone_image', 'create-site']).returncode:
                sys.exit('the site was not made')
        serve(wsgi())
    elif command == 'create-site':
        app = database()
        name = env('SITE_ID', 'Plone')
        if name in app.objectIds():
            print(f'the site {name} exists')
            return
        if len(env('ADMIN_PASSWORD')) < 8:
            sys.exit('ADMIN_PASSWORD (8 characters or more) is needed for the first administrator')
        answers = {'site_id': name, 'title': env('SITE_TITLE', 'Plone'), 'description': env('SITE_DESCRIPTION'), 'default_language': env('SITE_LANGUAGE', 'en'),
                   'portal_timezone': env('SITE_TIMEZONE', 'UTC'), 'setup_content': truth('SITE_EXAMPLE_CONTENT', 'true')}
        create_site(app, answers, env('SITE_DISTRIBUTION', 'volto'), env('ADMIN_USER', 'admin'), env('ADMIN_PASSWORD'), env('ADMIN_EMAIL', 'admin@example.com'))
        transaction.commit()
        print(f'the site {name} is ready')
    elif command == 'upgrade':
        app = database()
        from plone.distribution.api import site as sites
        from zope.component.hooks import setSite
        for site in sites.get_sites(app):
            setSite(site)
            upgrade_site(site)
            transaction.commit()
            print(f'the site {site.getId()} is at', site.portal_migration.getInstanceVersion())
    elif command == 'pack':
        import Zope2
        app = database()
        Zope2.DB.pack(days=float(env('PACK_DAYS', '7')))
        print('packed')
    elif command == 'addzopeuser':
        app = database()
        app.acl_users._doAddUser(rest[0], rest[1], ['Manager'], [])
        transaction.commit()
        print(f'{rest[0]} is an administrator of Zope')
    elif command == 'run':
        import runpy
        app = database()
        sys.argv = rest
        runpy.run_path(rest[0], init_globals={'app': app}, run_name='__main__')
    else:
        os.execvp(command, args)


if __name__ == '__main__':
    main(sys.argv[1:])
