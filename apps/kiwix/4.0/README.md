# kiwix 4.0

Kiwix 4.0.0, serves Wikipedia, books and courses without internet. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

For schools and places with a bad connection. Put the `.zim` files from <https://library.kiwix.org> on the volume and add each to the list: `kiwix-manage /data/library.xml add /data/wikipedia_pt_all.zim`.

| Path / port / variable | What |
|---|---|
| `/data` | The `.zim` files and `library.xml`: needs a volume (the Portuguese Wikipedia is several GB) |
| 8080 | Web page with search |

The project only publishes an MD5 checksum. The SHA-256 pinned here is ours, taken from a file whose MD5 matched.
