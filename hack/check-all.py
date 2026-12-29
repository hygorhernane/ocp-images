#!/usr/bin/env python3
"""Check local images the way OpenShift runs them: random UID, group 0, no capabilities, read-only root; then compare
the version the program reports and the labels with image.yaml. Usage: hack/check-all.py [<app>/<series> ...]
Environment: REGISTRY (default localhost/ocp), JOBS (8)."""
import concurrent.futures as cf, glob, json, os, random, re, subprocess, sys
import yaml

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
reg = os.environ.get('REGISTRY', 'localhost/ocp')
meta = {'/'.join(f.split('/')[1:3]): yaml.safe_load(open(f)) for f in sorted(glob.glob('apps/*/*/image.yaml'))}


def run(img, *cmd, entry=None):
    a = ['podman', 'run', '--rm', '--network=none', '--user', f'{random.randint(10000, 60000)}:0', '--cap-drop=ALL', '--security-opt=no-new-privileges',
         '--read-only', '--tmpfs', '/tmp', '--tmpfs', '/run', '--pids-limit=512']
    if entry: a += ['--entrypoint', entry]
    r = subprocess.run([*a, img, *cmd], capture_output=True, text=True, timeout=120); return r.returncode, r.stdout + r.stderr


def one(k):
    m = meta[k]; img = f"{reg}/{m['name']}:{m['version']}-{m['revision']}"; out = []
    r = subprocess.run(['podman', 'image', 'inspect', img], capture_output=True, text=True)
    if r.returncode: return k, False, 'no such image: ' + img
    c = json.loads(r.stdout)[0]; cfg = c['Config']; lab = cfg.get('Labels') or {}; ok = True
    want = {'org.opencontainers.image.version': str(m['version']), 'org.opencontainers.image.revision': None}
    v = lab.get('org.opencontainers.image.version') or lab.get('version')
    if v and not (str(v).startswith(str(m['version'])) or str(m['version']).startswith(str(v))): ok = False; out.append(f'label says {v}')
    if cfg.get('User', '').split(':')[0] in ('', '0', 'root'): ok = False; out.append('runs as root by default')
    name = m['name']; ep = cfg.get('Entrypoint') or cfg.get('Cmd') or []
    php = name.startswith('php') or name.endswith('-fpm'); cmds = (CHECK.get(name) or []) + (PHP if php else []) or None
    if cmds is None: return k, ok, 'NO CHECK ' + str(ep) + ' ' + '; '.join(out)
    for entry, args, pat in cmds:
        rc, o = run(img, *args, entry=entry); pat = pat.replace('{v}', re.escape(str(m['version'])))
        g = re.search(pat, o)
        if not g: ok = False; out.append(f'{entry} {args}: rc={rc} wanted /{pat}/ got {o[-300:]!r}')
        else: out.append(g[0].replace('\n', ' ')[:90])
    return k, ok, '; '.join(out)


PHP = [('php', ['-r', 'echo "PHP ", PHP_VERSION, " redis ", phpversion("redis"), " uid ", getmyuid(), PHP_EOL;'], r'PHP 8\.\d+\.\d+ redis 6\.4\.0')]
CHECK = yaml.safe_load(open('hack/checks.yaml')) if os.path.exists('hack/checks.yaml') else {}
if __name__ == '__main__':
    bad = 0
    with cf.ThreadPoolExecutor(int(os.environ.get('JOBS', 8))) as ex:
        for k, ok, t in ex.map(one, sys.argv[1:] or list(meta)):
            bad += not ok; print('ok    ' if ok else 'FAILED', k, t, flush=True)
    print(f'{bad} failed'); sys.exit(bool(bad))
