// Copy the bundled content (themes, folders) to the volume, then run the command. The user's files stay; the bundled themes are refreshed.
const fs = require('fs'), path = require('path');
process.umask(0o007);
const src = '/usr/share/ghost/content', dst = '/var/lib/ghost/content', ui = path.join(src, 'files/ghost-ui');
for (const d of fs.readdirSync(src)) fs.cpSync(path.join(src, d), path.join(dst, d), { recursive: true, force: d === 'themes' });
for (const d of ['data', 'images', 'files', 'media', 'logs', 'settings', 'adapters', 'public']) fs.mkdirSync(path.join(dst, d), { recursive: true });
// Browser scripts of an older image go away.
for (const d of fs.readdirSync(path.join(dst, 'files/ghost-ui'))) if (!fs.existsSync(path.join(ui, d))) fs.rmSync(path.join(dst, 'files/ghost-ui', d), { recursive: true, force: true });
// Pages load these scripts from the site itself, unless <name>__url says otherwise. LOCAL_SCRIPTS=false: from the public CDN, as Ghost does by itself.
if (process.env.LOCAL_SCRIPTS !== 'false' && process.env.url) {
  const base = process.env.url.replace(/\/+$/, '') + '/content/files/ghost-ui', at = (name, file) => `${base}/${fs.readdirSync(ui).find((d) => d.startsWith(name + '-'))}/${file}`;
  for (const [key, name] of Object.entries({ portal: 'portal', sodoSearch: 'sodo-search', announcementBar: 'announcement-bar', comments: 'comments-ui', adminToolbar: 'admin-toolbar', signupForm: 'signup-form' })) process.env[`${key}__url`] ??= at(name, `${name}.min.js`);
  process.env.sodoSearch__styles ??= at('sodo-search', 'main.css');
}
const [cmd, ...args] = process.argv.slice(2);
if (cmd === 'node') { process.argv = [process.argv[0], path.resolve(args[0]), ...args.slice(1)]; require(process.argv[1]); }
else process.execve ? process.execve(cmd, [cmd, ...args]) : process.exit(require('child_process').spawnSync(cmd, args, { stdio: 'inherit' }).status ?? 1);
