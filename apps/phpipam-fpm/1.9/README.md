# phpipam-fpm 1.9

phpIPAM 1.9.5 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Run `phpipam-setup` with the same image as an init container or a Job: it makes the tables in an empty database and sets the password of `Admin` from `ADMIN_PASSWORD`. After a new version, the administrator opens `/upgrade`.

| Path / variable | What |
|---|---|
| `/var/phpipam` | Only the logo: a small volume, or an emptyDir |
| `IPAM_DATABASE_HOST`, `IPAM_DATABASE_NAME`, `IPAM_DATABASE_USER`, `IPAM_DATABASE_PASS` | MySQL or MariaDB; `_FILE` also works |
| `IPAM_DISABLE_INSTALLER` | `true` in the image: nobody can install over it from the web |
| `IPAM_TRUST_X_FORWARDED=true` | Behind a Route |
| `OFFLINE_MODE=true` | No calls to the internet |

Looking for hosts with ping isn't possible: OpenShift doesn't give containers that right. Addresses are kept by hand, by import or through the API.
