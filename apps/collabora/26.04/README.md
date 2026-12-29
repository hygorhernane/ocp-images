# collabora (Collabora Online Development Edition 26.04)

Collabora Online (CODE), the online office server behind Nextcloud Office, openDesk and other WOPI hosts, from
Collabora's signed RPM repository on UBI 10. Port 9980, plain HTTP (the Route or ingress terminates TLS).

Runs under OpenShift's `restricted-v2`: no capabilities (documents are isolated with Landlock and seccomp instead of
chroot jails), any UID (mapped to the `cool` user with nss_wrapper, as Collabora's own container does), read-only
root with `/tmp` writable. No private key in the image: the WOPI proof key is generated at start or mounted.

| Variable | Default |
|---|---|
| `COOL_WOPI_HOSTS` | WOPI hosts allowed to open documents, regex, comma separated, e.g. `https://cloud\.example\.com` |
| `COOL_SERVER_NAME` | public host name, when it differs from the request's Host |
| `COOL_PROOF_KEY_FILE` | PEM RSA key (`openssl genrsa -traditional 2048`); mount one Secret in every replica, otherwise each pod makes its own |
| `COOL_ADMIN_USER`, `COOL_ADMIN_PASSWORD` (or `_FILE`) | admin console at `/browser/dist/admin/admin.html`; off when unset |
| `COOL_LOG_LEVEL` | `warning` |
| `COOL_EXTRA_PARAMS` | more `--o:key=value` options for coolwsd |

Notes:
- Collabora calls the WOPI host over HTTPS: give it the host's CA (mount a bundle over
  `/etc/pki/tls/certs/ca-bundle.crt`) or it logs a certificate warning for each document.
- A document lives in the pod that opened it. With more than one replica, route on the `WOPISrc` query parameter
  (consistent hash), as Collabora's own Helm chart does.
- CODE is the free development edition (MPL-2.0); Collabora sells supported builds for production.
- Converting files without an editor: `curl -F data=@file.docx http://<host>:9980/cool/convert-to/pdf` (allowed
  client addresses: `--o:net.post_allow.host[N]=<regex>`).
