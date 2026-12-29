#!/usr/bin/env python3
"""Adapt Fedora's php.spec to build against the public Hummingbird repository only.
Drops extensions whose build libraries are not public (none of them is in Red Hat's runtime image),
and uses PHP's bundled gd instead of the system one (its headers need X11 libraries that are not public)."""
import re, sys
p = sys.argv[1]; s = open(p).read()
DROP_PKGS = ['odbc', 'snmp', 'enchant', 'pspell']
for b in ['freetds', 'tidy', 'db4', 'qdbm', 'firebird', 'pspell']:
    s = re.sub(r'^%bcond_without(\s+)' + b + r'\b', r'%bcond_with\1' + b, s, flags=re.M)
lines = s.split('\n'); out = []; skip = False; in_loop = False
for ln in lines:
    if re.match(r'^%package\s+(' + '|'.join(DROP_PKGS) + r')\s*$', ln):
        skip = True; continue
    if skip and (ln.startswith('%package ') or ln.startswith('%prep') or ln.startswith('%if') or ln.startswith('%endif') or ln.startswith('%else')):
        skip = False
    if skip: continue
    if re.match(r'^BuildRequires:\s*(systemtap-sdt|smtpdaemon|tokyocabinet-devel)', ln): continue
    if re.search(r'--with-tcadb=', ln): ln = re.sub(r'--with-tcadb=\S+', '--without-tcadb', ln)
    if re.match(r'^BuildRequires:\s*pkgconfig\(gdlib\)', ln):
        out += ['BuildRequires: libjpeg-turbo-devel', 'BuildRequires: libwebp-devel', 'BuildRequires: freetype-devel',
                'BuildRequires: libpng-devel']; continue
    if re.search(r'--with-(snmp|pdo-odbc|unixODBC|pspell)=shared', ln): continue
    if re.search(r'--with-enchant=shared\s*$', ln): ln = ln.replace('--with-enchant=shared', '--without-enchant'); 
    ln = ln.replace('--enable-dtrace', '--disable-dtrace')
    ln = ln.replace('--with-external-gd', '--with-jpeg --with-webp --with-freetype')
    if re.match(r'^cat files\.pdo_odbc', ln): continue
    if re.match(r'^%files\s+(' + '|'.join(DROP_PKGS) + r')\b', ln): continue
    if ln.startswith('for mod in pgsql'): in_loop = True
    if in_loop:
        ln = re.sub(r'\s(odbc|snmp|enchant|pspell|pdo_odbc)(?=\s|\\|$)', '', ln)
        if not ln.rstrip().endswith('\\'): in_loop = False
    if re.match(r'^\s+[a-z0-9_ ]+\\\s*$', ln) and re.search(r'\s(pdo_odbc|enchant|pspell|odbc|snmp)\s', ln + ' '):
        ln = re.sub(r'\s(odbc|snmp|enchant|pspell|pdo_odbc)(?=\s)', '', ln)
    out.append(ln)
s = '\n'.join(out)
open(p, 'w').write(s)
left = [m for m in ['unixODBC', 'net-snmp', 'enchant-2', 'aspell', 'gdlib', 'systemtap'] if re.search(r'^BuildRequires:.*' + re.escape(m), s, re.M)]
print('patched', p, 'remaining:', left)
