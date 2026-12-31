# ghost 6.85

Ghost 6.85.2 (npm package, integrity checked) on Red Hat's hardened Node.js 24. Runs as any UID with a read-only root (`/tmp` must be writable). The first visit to `/ghost` creates the owner.

| Path / port / variable | What |
|---|---|
| `/var/lib/ghost` | Images, themes, files: needs a volume |
| 2368 | Site and `/ghost` |
| `url` | Public address, with `https://` |
| `database__connection__host`, `database__connection__user`, `database__connection__password`, `database__connection__database` | MySQL 8: the only database Ghost supports in production |
| `mail__transport`, `mail__options__host`, `mail__options__port`, `mail__options__auth__user`, `mail__options__auth__pass` | Mail server |
| `LOCAL_SCRIPTS` | `true`: the browser gets the scripts for sign-up, search and comments from this image. `false`: from the public CDN jsDelivr, as Ghost does by default |

Any Ghost setting works as a variable, with `__` between the levels. Run one replica: Ghost doesn't support more.

The scripts are listed in `ui.txt` with their checksums. The start copies them to `/var/lib/ghost/content/files/ghost-ui` and removes those of older images. They need `url`.
