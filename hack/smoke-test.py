#!/usr/bin/env python3
"""Start images the way OpenShift runs them (random UID, group 0, no capabilities, read-only root) and use them: write
something, read it back, restart where it says so. What to do per image is in hack/smoke.yaml.
Usage: hack/smoke-test.py [<image name> ...]        no arguments: every image in smoke.yaml
Environment: REGISTRY (default localhost/ocp), JOBS (4), CLEAN=1 to remove each image that passes, KEEP=1 to keep failed containers.
Each test has its own pod, so nothing is reachable from outside this machine; helpers (PostgreSQL, Valkey, ...) run beside the app."""
import base64, concurrent.futures as cf, glob, http.cookiejar, json, os, random, re, ssl, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
import yaml

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
reg = os.environ.get('REGISTRY', 'localhost/ocp'); T = yaml.safe_load(open('hack/smoke.yaml')); HELP = T.pop('helpers')
meta = {}
for f in sorted(glob.glob('apps/*/*/image.yaml')): m = yaml.safe_load(open(f)); meta.setdefault(m['name'], []).append(m)
sh = lambda *a, **k: subprocess.run(a, capture_output=True, text=True, **{'timeout': 180, **k})


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): return None


new_opener = lambda: urllib.request.build_opener(NoRedirect, urllib.request.HTTPSHandler(context=ssl._create_unverified_context()), urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))


def http_step(opener, sub, saved, dead, s, base, wait):   # one HTTP step; returns what went wrong, or None
    body = sub(s.get('body')); h = {k: str(v) for k, v in sub(s.get('headers') or {}).items()}
    if isinstance(body, (dict, list)) and not s.get('form'): body = json.dumps(body); h.setdefault('Content-Type', 'application/json')
    if s.get('form'): body = urllib.parse.urlencode(body); h.setdefault('Content-Type', 'application/x-www-form-urlencoded')
    if s.get('auth'): h['Authorization'] = 'Basic ' + base64.b64encode(sub(s['auth']).encode()).decode()
    want = s.get('status', 200); want = want if isinstance(want, list) else [want]; end = time.time() + wait; last = ''
    while True:
        try:
            r = opener.open(urllib.request.Request(base + sub(s['path']), data=body.encode() if body else None, headers=h, method=s.get('method') or ('POST' if body else 'GET')), timeout=30)
            code, text, hd = r.status, r.read().decode(errors='replace'), r.headers
        except urllib.error.HTTPError as e: code, text, hd = e.code, e.read().decode(errors='replace'), e.headers
        except Exception as e: code, text, hd = 0, repr(e), {}
        g = re.search(sub(str(s.get('want', ''))), text + '\n' + str(hd), re.S)
        if code in want and g:
            for k, p in (s.get('save') or {}).items():
                q = re.search(p, text + '\n' + str(hd), re.S)
                if not q: return f'{s["path"]}: nothing to save for {k} in {text[:200]!r}'
                saved[k] = q[1]
            return None
        last = f'{s["path"]}: got {code}, wanted {want} /{s.get("want", "")}/: {text[:300]!r}'
        if time.time() > end: return last
        if dead(): return 'the app stopped; ' + last
        time.sleep(1)


def test(name, m):
    img = f"{reg}/{m['name']}:{m['version']}-{m['revision']}"; t = T[name]; pod = f'smoke-{name}-{random.randint(1000, 9999)}'; uid = random.randint(10000, 60000)
    port = t.get('port'); saved = {}; done = []; start = time.time()
    sub = lambda s: re.sub(r'\$\{(\w+)\}', lambda g: str(saved.get(g[1], g[0])), s) if isinstance(s, str) else {k: sub(v) for k, v in s.items()} if isinstance(s, dict) else [sub(x) for x in s] if isinstance(s, list) else s
    def run(cname, image, spec, extra=()):
        a = ['podman', 'run', '--pod', pod, '--name', f'{pod}-{cname}', '--pull=missing', *extra]
        for k, v in (spec.get('env') or {}).items(): a += ['-e', f'{k}={v}']
        for v in spec.get('volumes') or []: a += ['-v', f'{pod}-{v.split(":")[0]}:{v.split(":")[1]}:U' if spec is not t else f'{pod}-{v}']
        for k, v in (spec.get('files') or {}).items():
            p = f'{tmp}/{cname}{k.replace("/", "_")}'; open(p, 'w').write(v); os.chmod(p, 0o644); a += ['-v', f'{p}:{k}:ro,z']
        if spec.get('entry'): a += ['--entrypoint', spec['entry']]
        return sh(*a, image, *[str(x) for x in spec.get('args') or []], timeout=600)
    ours = ['--user', f'{uid}:0', '--cap-drop=ALL', '--security-opt=no-new-privileges', '--read-only', '--tmpfs', '/tmp:mode=1777', '--pids-limit=2048']
    tmp = f'build/smoke/{pod}'; os.makedirs(tmp, exist_ok=True); tmp = os.path.abspath(tmp)
    opener = new_opener()
    dead = lambda: sh('podman', 'inspect', '-f', '{{.State.Status}}', f'{pod}-app').stdout.strip() == 'exited'   # don't wait for an app that is gone
    http_ = lambda s, base, wait: http_step(opener, sub, saved, dead, s, base, wait)
    try:
        r = sh('podman', 'pod', 'create', '--name', pod, '--infra-name', pod + '-infra', '--shm-size=256m', *(['-p', f'127.0.0.1::{port}'] if port else []))
        if r.returncode: return name, False, r.stderr[-300:]
        for h in t.get('needs') or []:
            r = run(h, HELP[h]['image'], HELP[h], ['-d'])
            if r.returncode: return name, False, f'helper {h}: {r.stderr[-300:]}'
            for _ in range(60):
                q = sh('podman', 'exec', f'{pod}-{h}', *HELP[h]['ready']) if HELP[h].get('ready') else None
                if q is None or q.returncode == 0: break
                time.sleep(1)
            else: return name, False, f'helper {h} is not ready: {q.stdout[-200:]}{q.stderr[-200:]}'
            for c in t.get('prepare_' + h) or []:
                q = sh('podman', 'exec', f'{pod}-{h}', *c)
                if q.returncode: return name, False, f'prepare {h}: {q.stderr[-300:]}'
        for i, b in enumerate(t.get('before') or []):   # one-off commands of the image itself (create the schema, ...)
            r = run(f'before{i}', b.get('image', img), {**b, 'env': {**(t.get('env') or {}), **(b.get('env') or {})}, 'volumes': t.get('volumes')} if not b.get('image') else b, ['--rm', *ours])
            if r.returncode and not b.get('may_fail'): return name, False, f'before {b.get("entry")} {b.get("args")}: {(r.stdout + r.stderr)[-500:]}'
            done.append('prepared')
        r = run('app', img, t, ['-d', *ours])
        if r.returncode: return name, False, r.stderr[-400:]
        if t.get('web'):   # PHP apps: our nginx image in front, with the app's site file and the code mounted from the app image
            d = glob.glob(f'apps/{name}/*/nginx-site.conf')[-1]; ng = meta['nginx'][-1]
            r = sh('podman', 'run', '-d', '--pod', pod, '--name', f'{pod}-web', *ours, '--mount', f'type=image,source={img},destination=/app', '-v', f'{os.path.abspath(d)}:/etc/nginx/conf.d/default.conf:ro,z',
                   *[x for v in t.get('volumes') or [] for x in ('-v', f'{pod}-{v}')], f"{reg}/nginx:{ng['version']}-{ng['revision']}")
            if r.returncode: return name, False, 'nginx: ' + r.stderr[-400:]
        base = ''
        if port: base = f"{t.get('scheme', 'http')}://127.0.0.1:" + sh('podman', 'port', pod + '-infra', str(port)).stdout.strip().rsplit(':', 1)[-1]
        first = True
        for s in t['steps']:
            if s.get('restart'):
                sh('podman', 'restart', '-t', '20', f'{pod}-app'); first = True; done.append('restarted')
                if port: base = base.rsplit(':', 1)[0] + ':' + sh('podman', 'port', pod + '-infra', str(port)).stdout.strip().rsplit(':', 1)[-1]
                continue
            wait = s.get('wait', t.get('start', 60) if first else 5); e = None
            if 'path' in s: e = http_(s, base, wait)
            else:
                end = time.time() + wait
                while True:
                    c = [str(x) for x in sub(s.get('exec') or s['run'])]
                    if 'exec' in s: r = sh('podman', 'exec', *(['-i'] if s.get('stdin') else []), f"{pod}-{s.get('in', 'app')}", *c, input=sub(s.get('stdin')), timeout=s.get('timeout', 180))
                    else: r = run('client', s['image'], {'args': c, 'entry': s.get('entry'), 'env': s.get('env')}, ['--rm'])
                    o = r.stdout + r.stderr; g = re.search(str(s.get('want', '')), o, re.S); e = None if g and (r.returncode == 0 or s.get('may_fail')) else f'{" ".join(c)[:120]}: rc={r.returncode} {o[-400:]!r}'
                    if e is None:
                        for k, p in (s.get('save') or {}).items(): saved[k] = re.search(p, o, re.S)[1]
                    if e is None or time.time() > end: break
                    if dead(): e = 'the app stopped; ' + e; break
                    time.sleep(1)
            if e:
                l = sh('podman', 'logs', '--tail', '15', f'{pod}-app'); return name, False, f'{s.get("say", "")} {e}\n      log: ' + (l.stdout + l.stderr)[-1500:].replace('\n', '\n      ')
            first = False; done.append(s.get('say') or s.get('path') or 'command')
        st = sh('podman', 'inspect', '-f', '{{.State.Running}} {{.RestartCount}}', f'{pod}-app').stdout.strip()
        if not st.startswith('true'): return name, False, 'the app stopped: ' + st
        return name, True, f'{time.time() - start:.0f}s: ' + ', '.join(done)
    except subprocess.TimeoutExpired as e: return name, False, f'timeout: {e.cmd[:6]}'
    finally:
        if not os.environ.get('KEEP'):
            sh('podman', 'pod', 'rm', '-f', '-t', '3', pod); vols = [v for v in sh('podman', 'volume', 'ls', '-q').stdout.split() if v.startswith(pod + '-')]
            if vols: sh('podman', 'volume', 'rm', '-f', *vols)
            for f in glob.glob(tmp + '/*'): os.remove(f)
            os.path.isdir(tmp) and os.rmdir(tmp)


if __name__ == '__main__':
    bad = 0; jobs = [(n, m) for n in (sys.argv[1:] or T) for m in meta[n]]
    with cf.ThreadPoolExecutor(int(os.environ.get('JOBS', 4))) as ex:
        for f in cf.as_completed([ex.submit(test, n, m) for n, m in jobs]):
            n, ok, t = f.result(); bad += not ok; print('ok    ' if ok else 'FAILED', n, t, flush=True)
            if ok and os.environ.get('CLEAN'):
                for m in meta[n]: sh('podman', 'rmi', f"{reg}/{n}:{m['version']}-{m['revision']}", f"{reg}/{n}:{m['version']}")
    print(f'{len(jobs) - bad} ok, {bad} failed'); sys.exit(bool(bad))
