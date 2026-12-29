# versitygw 1.12

Versity S3 Gateway 1.12.0, S3 access to a folder or file system. It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

Serves a volume as S3 buckets: each top folder is a bucket and each object is a normal file. The volume must support extended attributes (CephFS and most local file systems do).

| Path / port / variable | What |
|---|---|
| `/data` | The files: needs a volume |
| 7070 | S3 API |
| `ROOT_ACCESS_KEY`, `ROOT_SECRET_KEY` | Administrator keys: required |
| `VGW_IAM_DIR` | Folder for more users; `VGW_HEALTH=/health` turns on a health address |
