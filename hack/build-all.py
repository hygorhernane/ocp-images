#!/usr/bin/env python3
"""Rebuild every image locally, in dependency order (PHP packages, php, php-fpm, apps), several at a time.
Usage: hack/build-all.py [<app>/<series> ...]      no arguments: all images
Environment: REGISTRY (default localhost/ocp), JOBS (images at a time, 5), RPM_JOBS (PHP package builds at a time, 2),
NO_CACHE=1 for a full rebuild, SKIP_RPMS=1 to keep the PHP packages of the last run.
Logs and results: build/logs/. Bases of our own (quay.io/hygorhernane/...) are taken from REGISTRY."""
import glob, os, subprocess, sys, threading, time
import yaml

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(root)
reg = os.environ.get('REGISTRY', 'localhost/ocp'); own = 'quay.io/hygorhernane/'
logs = 'build/logs'; os.makedirs(logs, exist_ok=True)
meta = {'/'.join(f.split('/')[1:3]): yaml.safe_load(open(f)) for f in sorted(glob.glob('apps/*/*/image.yaml'))}
by_ref = {f"{m['name']}:{m['version']}": k for k, m in meta.items()}
want = sys.argv[1:] or list(meta)
tasks = {}   # name: (command, environment, dependencies, slot)
for k in want:
    m, env, deps = meta[k], dict(os.environ, REGISTRY=reg), []
    base = str(m.get('base', ''))
    if base.startswith(own):
        ref = base[len(own):]; env['BASE_IMAGE'] = f'{reg}/{ref}'
        dep = by_ref.get(ref)
        if dep is None: sys.exit(f'{k}: base {ref} is not an image of this repository')
        deps.append(dep)
    rpms = m.get('rpms') or (k.replace('/', '-') if os.path.isdir(f'apps/{k}/rpm') else None)
    if rpms and not os.environ.get('SKIP_RPMS'):
        r = 'rpms:' + rpms; deps.append(r)
        tasks[r] = (['hack/build-rpms.sh', 'apps/' + rpms.replace('-', '/', 1)], dict(os.environ), [], 'rpm')
    tasks[k] = (['hack/build.sh', 'apps/' + k], env, deps, 'image')
slots = {'image': threading.Semaphore(int(os.environ.get('JOBS', 5))), 'rpm': threading.Semaphore(int(os.environ.get('RPM_JOBS', 2)))}
done = {t: threading.Event() for t in tasks}; result = {}


def run(name):
    cmd, env, deps, slot = tasks[name]
    for d in deps:
        if d in done: done[d].wait()
    if any(result.get(d, 'ok') != 'ok' for d in deps): result[name] = 'skipped (base failed)'
    else:
        with slots[slot]:
            t = time.time(); log = f"{logs}/{name.replace('/', '-').replace(':', '-')}.log"
            with open(log, 'w') as f: rc = subprocess.run(['nice', '-n', '10', *cmd], env=env, stdout=f, stderr=subprocess.STDOUT).returncode
            result[name] = 'ok' if rc == 0 else f'FAILED rc={rc}, see {log}'
            print(f"{time.strftime('%H:%M:%S')} {name}: {result[name]} ({time.time() - t:.0f}s)", flush=True)
    done[name].set()


ts = [threading.Thread(target=run, args=(n,)) for n in tasks]
[t.start() for t in ts]; [t.join() for t in ts]
bad = {k: v for k, v in result.items() if v != 'ok'}
print(f'{len(result) - len(bad)} ok, {len(bad)} not ok'); [print(' ', k, v) for k, v in bad.items()]
sys.exit(bool(bad))
