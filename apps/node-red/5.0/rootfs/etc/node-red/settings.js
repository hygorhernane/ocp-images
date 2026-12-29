// Settings of this image, from environment variables. Mount your own file here to replace them.
const e = process.env;
module.exports = {
  uiHost: '0.0.0.0', uiPort: Number(e.NODE_RED_PORT || 1880), flowFile: 'flows.json', flowFilePretty: true,
  credentialSecret: e.NODE_RED_CREDENTIAL_SECRET || undefined,
  adminAuth: e.NODE_RED_USERNAME && e.NODE_RED_PASSWORD_HASH ? { type: 'credentials', users: [{ username: e.NODE_RED_USERNAME, password: e.NODE_RED_PASSWORD_HASH, permissions: '*' }] } : undefined,
  telemetry: { enabled: false, updateNotification: false },
  logging: { console: { level: e.NODE_RED_LOG_LEVEL || 'info', metrics: false, audit: false } },
  editorTheme: { tours: false, projects: { enabled: false } },
  functionExternalModules: true, exportGlobalContextKeys: false,
};
