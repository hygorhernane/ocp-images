// Starts the built server and stops it well: as the container's first process, Node.js would ignore SIGTERM. Requests
// that are being served are finished first (at most STOP_SECONDS).
const http = require('node:http');
const create = http.createServer;
const servers = [];
http.createServer = (...args) => { const s = create.apply(http, args); servers.push(s); return s; };
let stopping = false;
for (const signal of ['SIGTERM', 'SIGINT']) {
  process.on(signal, () => {
    if (stopping) return;
    stopping = true;
    setTimeout(() => process.exit(0), 1000 * Number(process.env.STOP_SECONDS || 30)).unref();
    Promise.all(servers.map((s) => new Promise((done) => s.close(done)))).then(() => process.exit(0));
  });
}
require('./packages/volto/build/server.js');
