// Writes /tmp/cryptpad/config.js and infra.js from CRYPTPAD_* variables (or copies mounted files from
// /etc/cryptpad). Every variable also reads from <NAME>_FILE.
const fs = require('fs');
const env = (name, dflt) => {
  const f = process.env[name + '_FILE'];
  if (f) { return fs.readFileSync(f, 'utf8').trim(); }
  const v = process.env[name];
  return (v === undefined || v === '') ? dflt : v;
};
const out = '/tmp/cryptpad';
fs.mkdirSync(out, { recursive: true });
for (const name of ['config.js', 'infra.js']) {
  if (fs.existsSync('/etc/cryptpad/' + name)) { fs.copyFileSync('/etc/cryptpad/' + name, `${out}/${name}`); }
}
const D = env('CRYPTPAD_DATA_DIR', '/var/cryptpad');
if (!fs.existsSync(`${out}/config.js`)) {
  const config = require('/cryptpad/config/config.example.js');
  Object.assign(config, {
    filePath: `${D}/datastore/`, archivePath: `${D}/data/archive`, pinPath: `${D}/data/pins`,
    taskPath: `${D}/data/tasks`, blockPath: `${D}/block`, blobPath: `${D}/blob`,
    blobStagingPath: `${D}/data/blobstage`, decreePath: `${D}/data/decrees`, logPath: false,
    logToStdout: true, logLevel: env('CRYPTPAD_LOG_LEVEL', 'info'), installMethod: 'container',
  });
  const admins = env('CRYPTPAD_ADMIN_KEYS', '');
  if (admins) { config.adminKeys = admins.split(/[\s,]+/).filter(Boolean); }
  const max = env('CRYPTPAD_MAX_UPLOAD_MB', '');
  if (max) { config.maxUploadSize = Number(max) * 1024 * 1024; }
  fs.writeFileSync(`${out}/config.js`, 'module.exports = ' + JSON.stringify(config, null, 2) + ';\n');
}
if (!fs.existsSync(`${out}/infra.js`)) {
  const infra = require('/cryptpad/config/infra.example.js');
  const origin = env('CRYPTPAD_ORIGIN');
  const sandbox = env('CRYPTPAD_SANDBOX_ORIGIN');
  if (!origin || !sandbox) { console.error('set CRYPTPAD_ORIGIN and CRYPTPAD_SANDBOX_ORIGIN (two different hosts), or mount /etc/cryptpad/infra.js'); process.exit(1); }
  Object.assign(infra.public, { origin, sandboxOrigin: sandbox, httpHost: '0.0.0.0' });
  fs.writeFileSync(`${out}/infra.js`, 'module.exports = ' + JSON.stringify(infra, null, 2) + ';\n');
}
