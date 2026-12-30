#!/usr/bin/env python3
"""The tests of hack/smoke.yaml on OpenShift: each image in a real pod under the restricted-v2 security rules, its data on a real volume, and the
app's container really stopped and started again where a test says "restart".
Usage: KUBECONFIG=... NS=<project> hack/smoke-test-ocp.py [<image name> ...]
The images must be in the project already (image streams with the same names and tags). The restart needs a cluster administrator (crictl on the node).
Environment: JOBS (4), KEEP=1 to keep failed pods, PULL_REGISTRY (default: the cluster's internal registry), STORAGE_CLASS (default: the cluster's)."""
import concurrent.futures as cf, glob, importlib.util, json, os, random, re, socket, subprocess, sys, time

here = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('smoke', here + '/smoke-test.py'); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
ns = os.environ['NS']; reg = os.environ.get('PULL_REGISTRY', f'image-registry.openshift-image-registry.svc:5000/{ns}')
oc = lambda *a, **k: subprocess.run(['oc', '-n', ns, *a], capture_output=True, text=True, **{'timeout': 120, **k})
SEC = {'allowPrivilegeEscalation': False, 'capabilities': {'drop': ['ALL']}, 'runAsNonRoot': True, 'seccompProfile': {'type': 'RuntimeDefault'}}
# Test helpers that need another image here: OpenShift gives them a random user too.
CLIENT = {'registry.access.redhat.com/hi/mariadb:11.8': 'quay.io/sclorg/mariadb-1011-c10s:latest'}   # a client with a shell
OURS = {'opensearch': 'opensearch', 'plone': 'plone', 'woodpecker': 'woodpecker-server'}                                                                  # our own image as the helper


def manifest(name, img, t, pod):
    cms = {}; vols = [{'name': 'tmp', 'emptyDir': {}}]; pvcs = []; init = []; main = []
    tag = lambda n: f"{reg}/{n}:{S.meta[n][-1]['version']}-{S.meta[n][-1]['revision']}"
    def c(cname, image, spec, ours=True, volumes=(), tmp=True):
        m = []; d = {'name': cname, 'image': image.replace('localhost/ocp/', reg + '/'), 'env': [{'name': k, 'value': str(v)} for k, v in (spec.get('env') or {}).items()], 'volumeMounts': m,
                     'securityContext': {**SEC, **({'readOnlyRootFilesystem': True} if ours else {})}}
        if spec.get('entry'): d['command'] = [spec['entry']]
        if spec.get('args'): d['args'] = [str(x) for x in spec['args']]
        for v in volumes: m.append({'name': v.split(':')[0], 'mountPath': v.split(':')[1]})
        if tmp: m.append({'name': 'tmp' if cname == 'app' else f'tmp-{cname}', 'mountPath': '/tmp'}); cname == 'app' or vols.append({'name': f'tmp-{cname}', 'emptyDir': {}})
        if spec.get('files'):
            vols.append({'name': f'files-{cname}', 'configMap': {'name': f'{pod}-{cname}'}}); cms[cname] = {}
            for k, v in spec['files'].items(): cms[cname][k.strip('/').replace('/', '_')] = v; m.append({'name': f'files-{cname}', 'mountPath': k, 'subPath': k.strip('/').replace('/', '_'), 'readOnly': True})
        return d
    for v in t.get('volumes') or []:
        n = v.split(':')[0]; pvcs.append(n); vols.append({'name': n, 'persistentVolumeClaim': {'claimName': f'{pod}-{n}'}})
    for h in t.get('needs') or []:   # helpers are sidecars that must be ready before anything of ours starts
        H = S.HELP[h]; d = c(h, tag(OURS[h]) if h in OURS else H['image'], H, ours=False); d['restartPolicy'] = 'Always'
        if h == 'postgres': d['env'].append({'name': 'PGDATA', 'value': '/pg/data'}); vols.append({'name': 'pg', 'emptyDir': {}}); d['volumeMounts'].append({'name': 'pg', 'mountPath': '/pg'})
        if h == 'mongo': vols.append({'name': 'mongo', 'emptyDir': {}}); d['volumeMounts'].append({'name': 'mongo', 'mountPath': '/data/db'})
        for v in H.get('volumes') or []:   # a folder the helper shares with the app
            n, path = v.split(':')[:2]; d['volumeMounts'].append({'name': n, 'mountPath': path}); n in {x['name'] for x in vols} or vols.append({'name': n, 'emptyDir': {}})
        if H.get('ready'): d['startupProbe'] = {'exec': {'command': [str(x) for x in H['ready']]}, 'periodSeconds': 2, 'timeoutSeconds': 5, 'failureThreshold': 90}
        init.append(d)
        for i, p in enumerate(t.get('prepare_' + h) or []): init.append(c(f'prepare-{h}-{i}', H['image'], {'entry': p[0], 'args': p[1:], 'env': H.get('env')}, ours=False))
    for i, b in enumerate(t.get('before') or []):
        b2 = b if b.get('image') else {**b, 'env': {**(t.get('env') or {}), **(b.get('env') or {})}}
        init.append(c(f'before-{i}', b.get('image', img), b2, volumes=(b.get('volumes') or []) if b.get('image') else t.get('volumes') or []))
    main.append(c('app', img, t, volumes=t.get('volumes') or []))
    if t.get('web'):   # PHP apps: our nginx image in front, with the app's site file and the code mounted from the app image
        site = open(glob.glob(f'apps/{name}/*/nginx-site.conf')[-1]).read()
        w = c('web', tag('nginx'), {'files': {'/etc/nginx/conf.d/default.conf': site}}, volumes=t.get('volumes') or [])
        w['volumeMounts'].append({'name': 'code', 'mountPath': '/app', 'readOnly': True}); vols.append({'name': 'code', 'image': {'reference': img, 'pullPolicy': 'IfNotPresent'}}); main.append(w)
    clients = {}
    for s in t['steps']:
        if 'run' in s and s['image'] not in clients:
            n = f'client{len(clients)}'; clients[s['image']] = n; d = c(n, CLIENT.get(s['image'], s['image']), {'env': s.get('env')}, ours=False); d['command'] = ['sh', '-c', 'sleep 3600']; main.append(d)
    meta = lambda n: {'name': n, 'labels': {'smoke': pod}}
    items = [{'apiVersion': 'v1', 'kind': 'ConfigMap', 'metadata': meta(f'{pod}-{k}'), 'data': v} for k, v in cms.items()]
    sc = {'storageClassName': os.environ['STORAGE_CLASS']} if os.environ.get('STORAGE_CLASS') else {}
    items += [{'apiVersion': 'v1', 'kind': 'PersistentVolumeClaim', 'metadata': meta(f'{pod}-{n}'), 'spec': {'accessModes': ['ReadWriteOnce'], 'resources': {'requests': {'storage': '2Gi'}}, **sc}} for n in pvcs]
    items.append({'apiVersion': 'v1', 'kind': 'Pod', 'metadata': {**meta(pod), 'annotations': {'openshift.io/required-scc': 'restricted-v2'}}, 'spec': {'enableServiceLinks': False, 'automountServiceAccountToken': False, 'terminationGracePeriodSeconds': 5,
        'securityContext': {'runAsNonRoot': True, 'seccompProfile': {'type': 'RuntimeDefault'}}, 'initContainers': init, 'containers': main, 'volumes': vols}})
    return {'apiVersion': 'v1', 'kind': 'List', 'items': items}, clients


def test(name, m):
    t = S.T[name]; pod = f"smoke-{name}-{random.randint(1000, 9999)}"; img = f"{reg}/{m['name']}:{m['version']}-{m['revision']}"; saved = {}; done = []; start = time.time(); restarts = 0; pf = None
    sub = lambda s: re.sub(r'\$\{(\w+)\}', lambda g: str(saved.get(g[1], g[0])), s) if isinstance(s, str) else {k: sub(v) for k, v in s.items()} if isinstance(s, dict) else [sub(x) for x in s] if isinstance(s, list) else s
    opener = S.new_opener(); port = t.get('port'); local = 0
    def get():
        r = oc('get', 'pod', pod, '-o', 'json'); return json.loads(r.stdout) if r.returncode == 0 else {}
    def state(p, cname='app'): return next((c for c in (p.get('status') or {}).get('containerStatuses') or [] if c['name'] == cname), {})
    def dead():
        s = state(get()); return s.get('restartCount', 0) > restarts or 'terminated' in (s.get('state') or {})
    def forward():   # oc port-forward ends when the app does not listen yet, so start it again when needed
        nonlocal pf
        if port and (pf is None or pf.poll() is not None):
            pf = subprocess.Popen(['oc', '-n', ns, 'port-forward', f'pod/{pod}', f'{local}:{port}'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            for _ in range(50):
                with socket.socket() as k:
                    if k.connect_ex(('127.0.0.1', local)) == 0: break
                time.sleep(0.1)
    def why(p):
        out = []
        for c in ((p.get('status') or {}).get('initContainerStatuses') or []) + ((p.get('status') or {}).get('containerStatuses') or []):
            st = c.get('state') or {}
            if 'waiting' in st or ('terminated' in st and st['terminated'].get('exitCode')): out.append(f"{c['name']}: {json.dumps(st)[:200]}")
        bad = next((o.split(':')[0] for o in out if 'PodInitializing' not in o), 'app'); l = oc('logs', pod, '-c', bad, '--tail=15'); prev = oc('logs', pod, '-c', bad, '--previous', '--tail=15')
        return '; '.join(out)[:600] + f'\n      log of {bad}: ' + (prev.stdout + '\n---\n' + l.stdout + l.stderr)[-1500:].replace('\n', '\n      ')
    try:
        doc, clients = manifest(name, img, t, pod); r = oc('apply', '-f', '-', input=json.dumps(doc))
        if r.returncode: return name, False, r.stderr[-500:]
        end = time.time() + 420
        while True:   # helpers, one-off commands, then the app's container
            p = get(); s = state(p)
            if 'running' in (s.get('state') or {}): break
            fails = [c for c in (p.get('status') or {}).get('initContainerStatuses') or [] if c.get('restartCount', 0) >= 2]
            if time.time() > end or s.get('restartCount', 0) or fails: return name, False, 'did not start: ' + why(p)
            time.sleep(1)
        scc = p['metadata']['annotations'].get('openshift.io/scc', '?'); uid = next(c for c in p['spec']['containers'] if c['name'] == 'app')['securityContext'].get('runAsUser')
        if not scc.startswith('restricted'): return name, False, f'the pod runs under {scc}, not under restricted'
        if port:
            with socket.socket() as k: k.bind(('127.0.0.1', 0)); local = k.getsockname()[1]
        base = f"{t.get('scheme', 'http')}://127.0.0.1:{local}"; first = True
        for s in t['steps']:
            if s.get('restart'):
                p = get(); cid = state(p)['containerID'].split('://')[1]; restarts += 1
                r = oc('debug', '-q', 'node/' + p['spec']['nodeName'], '--', 'chroot', '/host', 'crictl', 'stop', '--timeout', '20', cid, timeout=180)
                if r.returncode: return name, False, 'restart: ' + (r.stdout + r.stderr)[-300:]
                for _ in range(120):
                    q = state(get())
                    if q.get('restartCount', 0) >= restarts and 'running' in (q.get('state') or {}): break
                    time.sleep(1)
                else: return name, False, 'the container did not come back: ' + why(get())
                first = True; done.append('restarted'); continue
            wait = s.get('wait', 2 * t.get('start', 60) if first else 10); e = None; end = time.time() + wait
            while True:
                if 'path' in s: forward(); e = S.http_step(opener, sub, saved, lambda: False, s, base, 0)
                else:
                    c = [str(x) for x in sub(s.get('exec') or ([s['entry']] if s.get('entry') else []) + s['run'])]
                    r = oc('exec', *(['-i'] if s.get('stdin') else []), pod, '-c', s.get('in', 'app') if 'exec' in s else clients[s['image']], '--', *c, input=sub(s.get('stdin')), timeout=s.get('timeout', 120))
                    o = r.stdout + r.stderr; g = re.search(str(s.get('want', '')), o, re.S); e = None if g and (r.returncode == 0 or s.get('may_fail')) else f'{" ".join(c)[:120]}: rc={r.returncode} {o[-400:]!r}'
                    if e is None:
                        for k, x in (s.get('save') or {}).items(): saved[k] = re.search(x, o, re.S)[1]
                if e is None or time.time() > end: break
                if dead(): e = 'the app stopped; ' + e; break
                time.sleep(1)
            if e: return name, False, f'{s.get("say", "")} {e}\n      ' + why(get())
            first = False; done.append(s.get('say') or s.get('path') or 'command')
        s = state(get())
        if s.get('restartCount', 0) != restarts or 'running' not in (s.get('state') or {}): return name, False, f'the app stopped by itself: {json.dumps(s)[:300]}'
        return name, True, f'{time.time() - start:.0f}s, {scc}, user {uid}: ' + ', '.join(done)
    except subprocess.TimeoutExpired as e: return name, False, f'timeout: {e.cmd[:8]}'
    except Exception as e: return name, False, f'{type(e).__name__}: {e}'
    finally:
        if pf: pf.kill()
        if not os.environ.get('KEEP'): oc('delete', 'pod,cm,pvc', '-l', f'smoke={pod}', '--wait=false')


if __name__ == '__main__':
    bad = 0; jobs = [(n, m) for n in (sys.argv[1:] or S.T) for m in S.meta[n]]
    with cf.ThreadPoolExecutor(int(os.environ.get('JOBS', 4))) as ex:
        for f in cf.as_completed([ex.submit(test, n, m) for n, m in jobs]):
            n, ok, t = f.result(); bad += not ok; print('ok    ' if ok else 'FAILED', n, t, flush=True)
    print(f'{len(jobs) - bad} ok, {bad} failed'); sys.exit(bool(bad))
