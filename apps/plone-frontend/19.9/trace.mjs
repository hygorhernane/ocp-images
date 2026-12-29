// Copies the built server, its public files and the packages it loads: node trace.mjs <workspace> <target>
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';

const { nodeFileTrace } = createRequire('/tmp/nft/')('@vercel/nft');
const [root, target] = process.argv.slice(2);
const app = path.join(root, 'packages/volto');
const { fileList, warnings } = await nodeFileTrace([path.join(app, 'build/server.js')], { base: root, processCwd: app });
const copy = (rel) => {
  const from = path.join(root, rel), to = path.join(target, rel);
  if (fs.existsSync(to) || fs.lstatSync(to, { throwIfNoEntry: false })) return;
  fs.mkdirSync(path.dirname(to), { recursive: true });
  const stat = fs.lstatSync(from);
  if (stat.isSymbolicLink()) fs.symlinkSync(fs.readlinkSync(from), to);
  else if (stat.isFile()) fs.copyFileSync(from, to);
};
for (const f of fileList) copy(f);
fs.cpSync(path.join(app, 'build'), path.join(target, 'packages/volto/build'), { recursive: true });
// At start the server looks up Volto's core add-ons and their public files.
const own = createRequire(path.join(app, 'package.json'));
for (const { package: name } of Object.values(JSON.parse(fs.readFileSync(path.join(app, 'package.json'))).coreAddons ?? {})) {
  const main = own.resolve(name), dir = fs.realpathSync(path.join(app, 'node_modules', name));
  for (const f of [main, path.join(dir, 'package.json'), path.join(app, 'node_modules', name)]) copy(path.relative(root, f));
  if (fs.existsSync(path.join(dir, 'public'))) fs.cpSync(path.join(dir, 'public'), path.join(target, path.relative(root, dir), 'public'), { recursive: true });
  console.log('core add-on', name);
}
for (const f of ['package.json', 'volto.config.js', 'LICENSE.md', 'locales']) fs.cpSync(path.join(app, f), path.join(target, 'packages/volto', f), { recursive: true });
console.log(fileList.size, 'files;', [...warnings].length, 'warnings');
for (const w of [...warnings].slice(0, 20)) console.log('  ', String(w.message).split('\n')[0].slice(0, 200));
