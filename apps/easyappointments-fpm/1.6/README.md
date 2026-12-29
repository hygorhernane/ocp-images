# easyappointments-fpm 1.6

Easy!Appointments 1.6.1 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

For the desks where citizens book a time: documents, health, enrolment. Run `easyappointments-setup` with the same image as an init container or a Job: it makes the tables or updates them, and gives the administrator (`administrator`) the password in `ADMIN_PASSWORD`.

| Path / variable | What |
|---|---|
| `/var/easyappointments` | Sessions, uploads, logs: needs a volume |
| `BASE_URL` | Public address, for the links in e-mails |
| `APP_LANGUAGE` | `english`, `portuguese-br`, ... |
| `DB_HOST`, `DB_NAME`, `DB_USERNAME`, `DB_PASSWORD` | MySQL or MariaDB |
