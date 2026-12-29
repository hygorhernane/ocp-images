# verdaccio 7.2

Verdaccio 7.2.1, private store for JavaScript packages, with copies of the public ones, on Red Hat's hardened Node.js 24. It's the project's own npm package, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

| Path / port / variable | What |
|---|---|
| `/verdaccio` | Packages, copies and the file with the people: needs a volume |
| `/etc/verdaccio/users` | Names and passwords as `htpasswd -B` writes them, from a Secret. Empty in the image: anyone may read, nobody can publish |
| `/etc/verdaccio/config.yaml` | All settings: mount your own over it |
| 4873 | Web page and registry; `/-/ping` |
| `VERDACCIO_PUBLIC_URL` | Public address |

New people can't sign up by themselves (`max_users: -1`). Packages that aren't here are fetched from registry.npmjs.org and kept; take `proxy` away in the settings for a closed network. One replica with a volume.
