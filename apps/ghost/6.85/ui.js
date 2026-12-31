// ui.js LIST DEFAULTS TARGET: put Ghost's browser scripts into TARGET, one folder per package, checked against LIST.
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process'), crypto = require('crypto');
const [list, defaults, target] = process.argv.slice(2), want = JSON.parse(fs.readFileSync(defaults));
for (const line of fs.readFileSync(list, 'utf8').split('\n').filter((l) => l && !l.startsWith('#'))) {
  const [name, version, key, integrity] = line.split(' '), dir = fs.mkdtempSync('/tmp/ui-');
  if (!version.startsWith(want[key].version + '.')) throw new Error(`${name}: Ghost wants ${want[key].version}, the list has ${version}`);
  execFileSync('npm', ['pack', `@tryghost/${name}@${version}`], { cwd: dir, stdio: 'ignore' });
  const file = path.join(dir, fs.readdirSync(dir)[0]);
  if ('sha512-' + crypto.createHash('sha512').update(fs.readFileSync(file)).digest('base64') !== integrity) throw new Error(`${name}: wrong checksum`);
  execFileSync('tar', ['-xzf', file, '-C', dir]);
  // The version is part of the address: browsers may keep the files for long.
  const to = path.join(target, `${name}-${version}`);
  fs.cpSync(path.join(dir, 'package/umd'), to, { recursive: true, filter: (f) => !f.endsWith('.map') });
  fs.cpSync(path.join(dir, 'package/LICENSE'), path.join(to, 'LICENSE'), { force: true });
  console.log(name, version, fs.readdirSync(to).join(' ').slice(0, 120));
}
