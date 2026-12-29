# radicale 3.9

Radicale 3.9.4, small server for calendars and address books (CalDAV, CardDAV), on Red Hat's hardened Python 3.13. It's the project's own package, checked against its checksum; the other packages have fixed versions. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Calendars are plain files on the volume: easy to back up, no database. People sign in with the file `/etc/radicale/users` or with LDAP.

| Path / port | What |
|---|---|
| `/var/radicale` | The calendars and address books: needs a volume |
| `/etc/radicale/users` | Names and passwords as `htpasswd -B` writes them, from a Secret. Empty in the image: nobody gets in |
| `/etc/radicale/config` | All settings: mount your own over it, for example for LDAP (`type = ldap`) |
| 5232 | CalDAV, CardDAV and a small web page (`/.web/`) |

Use a Route with TLS: the password goes along with every request. One replica.
