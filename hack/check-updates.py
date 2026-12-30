#!/usr/bin/env python3
"""Which images have a newer upstream release? Reads image.yaml and the Containerfile of every image, builds nothing.

  python3 hack/check-updates.py              all images
  python3 hack/check-updates.py nats gitea   some
  python3 hack/check-updates.py --all        also list the images that are up to date

How: the GitHub (or GitLab, Codeberg) repositories, PyPI and npm packages named in the two files are asked for their
releases. The release that carries today's version shows how this project writes its version numbers; newer ones written the
same way are reported. "same series" = only the last number differs: raise and rebuild. "new series" = look at it first.
hack/updates.yaml names the place to ask for images whose files don't. The rest is printed at the end, to be checked by hand.
"""
import concurrent.futures as cf, glob, json, os, re, subprocess, sys, urllib.request
import yaml

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'apps')
cache = {}
HINTS = yaml.safe_load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'updates.yaml'), encoding='utf-8'))


def nums(s):
    return tuple(int(x) for x in re.findall(r'\d+', s))


def git_tags(url):
    if url not in cache:
        env = dict(os.environ, GIT_TERMINAL_PROMPT='0', GIT_ASKPASS='/bin/true')
        o = subprocess.run(['git', 'ls-remote', '--tags', '--refs', url], capture_output=True, text=True, timeout=120, env=env)
        cache[url] = [l.split('refs/tags/')[1] for l in o.stdout.splitlines() if 'refs/tags/' in l]
    return cache[url]


def get(url):
    r = urllib.request.Request(url, headers={'User-Agent': 'open-charts-update-check'})
    return json.load(urllib.request.urlopen(r, timeout=60))


def newer(tags, version):
    """Releases written like the one of this version, with a higher number."""
    v = r'([._-])'.join(map(re.escape, version.split('.')))
    shapes = [m for m in (re.fullmatch(r'(.*?)(?<!\d)(?P<v>' + v + r')(?!\d)(?![._-]\d)(?P<end>.*)', t) for t in tags) if m]
    if not shapes:
        return None
    m = min(shapes, key=lambda m: len(m.string))
    start, end = m.string[:m.start('v')], m['end']
    parts, seps = version.count('.') + 1, ''.join(sorted(set(re.findall(r'[._-]', m['v'])))) or '.'
    number = r'((?:0|[1-9]\d*)(?:[%s](?:0|[1-9]\d*)){%d,%d})' % (re.escape(seps), max(0, parts - 2), parts)
    pat = re.compile(re.escape(start) + number + re.escape(end))
    found = {nums(x[1]): x[1] for x in map(pat.fullmatch, tags) if x}
    now = nums(version)
    return [found[k] for k in sorted(found) if k > now and (len(k) == parts or k[:parts - 1] == now[:-1] or k[:parts] == now)]


def check(path):
    y = yaml.safe_load(open(path, encoding='utf-8'))
    d = os.path.dirname(path)
    name, version = y['name'], str(y['version'])
    text = open(path, encoding='utf-8').read() + open(os.path.join(d, 'Containerfile'), encoding='utf-8').read()
    text = re.sub(r'\$\{?(\w+)\}?', lambda m: (re.search(r'ARG ' + m[1] + r'=(\S+)', text) or [m[0], m[0]])[1], text)
    repos = list(dict.fromkeys(re.findall(r'https://(?:github\.com|gitlab\.com|codeberg\.org)/[\w.-]+/[\w.-]+', text)))
    repos = [r.removesuffix('.git') for r in repos]
    if HINTS.get(name) == 'rpm':
        return name, version, [], 'Red Hat package', os.path.basename(d)
    repos = [HINTS[name]] if name in HINTS else repos
    seen = None
    for r in repos:
        n = newer(git_tags(r), version)
        if n is not None:
            seen = (n, r)
            break
    if not seen:
        for pkg in dict.fromkeys(re.findall(r'(?m)\b([A-Za-z][\w.-]+)(?:\[[^\]]*\])?==' + re.escape(version) + r'\b', text) + [name]):
            try:
                rel = get(f'https://pypi.org/pypi/{pkg}/json')['releases']
            except Exception:
                continue
            if version in rel:
                ok = [v for v, f in rel.items() if f and not all(i['yanked'] for i in f) and re.fullmatch(r'[\d.]+', v)]
                seen = (sorted((v for v in ok if nums(v) > nums(version)), key=nums), f'PyPI {pkg}')
                break
    if not seen:
        return name, version, None, None, os.path.basename(d)
    return name, version, seen[0], seen[1], os.path.basename(d)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('-')]
    files = sorted(f for f in glob.glob(os.path.join(ROOT, '*', '*', 'image.yaml')) if not args or f.split(os.sep)[-3] in args)
    with cf.ThreadPoolExecutor(12) as ex:
        rows = list(ex.map(check, files))
    series = {}
    for n, v, *_ in rows:
        series.setdefault(n, []).append(nums(v))
    same, new, hand, ok = [], [], [], []
    for n, v, found, src, folder in rows:
        if found is None:
            hand.append(f'{n} {v}')
            continue
        s = [x for x in found if nums(x)[:len(nums(v)) - 1] == nums(v)[:-1]]
        o = [x for x in found if x not in s and nums(x) > max(series[n])] if nums(v) == max(series[n]) else []
        if s:
            same.append(f'{n:26} {v:16} -> {s[-1]:16} {src}')
        if o:
            new.append(f'{n:26} {v:16} -> {o[-1]:16} {src}')
        if not s and not o:
            ok.append(f'{n} {v}')
    print(f'== same series: {len(same)}', *same, f'== new series: {len(new)}', *new, sep='\n')
    print(f'== up to date: {len(ok)}' + (' ' + ', '.join(ok) if '--all' in sys.argv else ''))
    print(f'== check by hand: {len(hand)}', ', '.join(hand), sep='\n')


main()
