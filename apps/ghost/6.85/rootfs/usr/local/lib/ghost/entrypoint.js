// Copy the bundled content (themes, folders) to the volume, then run the command. The user's files stay; the bundled themes are refreshed.
const fs = require('fs'), path = require('path');
process.umask(0o007);
const src = '/usr/share/ghost/content', dst = '/var/lib/ghost/content';
for (const d of fs.readdirSync(src)) fs.cpSync(path.join(src, d), path.join(dst, d), { recursive: true, force: d === 'themes' });
for (const d of ['data', 'images', 'files', 'media', 'logs', 'settings', 'adapters', 'public']) fs.mkdirSync(path.join(dst, d), { recursive: true });
const [cmd, ...args] = process.argv.slice(2);
if (cmd === 'node') { process.argv = [process.argv[0], path.resolve(args[0]), ...args.slice(1)]; require(process.argv[1]); }
else process.execve ? process.execve(cmd, [cmd, ...args]) : process.exit(require('child_process').spawnSync(cmd, args, { stdio: 'inherit' }).status ?? 1);
