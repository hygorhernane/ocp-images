# postfix (Postfix 3.11.8)

Postfix SMTP relay for apps in the cluster, built from Wietse Venema's signed source on Red Hat's hardened minimal image (signature checked
against `keys/wietse.pgp`, tarball SHA-256 pinned). LMDB tables (RHEL 10 has no Berkeley DB), TLS, SASL client
login to a smarthost, PCRE2. Port 2525. Any UID, no capabilities, read-only root; the queue is
`/var/spool/postfix` (a volume).

| Variable | Default |
|---|---|
| `POSTFIX_MYHOSTNAME` | the pod's host name |
| `POSTFIX_MYNETWORKS` | `127.0.0.0/8 10.0.0.0/8 172.16.0.0/12 192.168.0.0/16` (who may relay) |
| `POSTFIX_RELAYHOST` | smarthost, e.g. `[smtp.example.com]:587`; empty = deliver directly (needs outbound port 25) |
| `POSTFIX_RELAY_USER`, `POSTFIX_RELAY_PASSWORD` (or `_FILE`) | login to the smarthost |
| `POSTFIX_EXTRA` | more `main.cf` lines, separated by `;` |

Admin commands: `oc exec deploy/postfix -- postfix-cmd postqueue -p` (the wrapper applies the same user mapping).

## How it runs without root

Postfix will not start unless it is root ("it takes privileges to toss privileges"), and no setting changes that.
openDesk's container solves it with a preload library that fakes root; this image does the same with its own,
small, open one: [`src/postfix-single-uid.c`](src/postfix-single-uid.c).

- Postfix's processes are told they start as root and their switches to the mail user are tracked; switching to
  any other user or group is refused with EPERM (logged), so features that need real user switching fail loudly:
  local delivery to Unix users, and local submission through `sendmail`/`postdrop` (use SMTP instead).
- Ownership changes to the mail user keep the file's current owner and group.
- Consequence: Postfix's own privilege separation between its processes is not available; all of them run as the
  pod's single unprivileged UID. The container itself never has root or capabilities.
