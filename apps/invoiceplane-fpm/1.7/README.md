# invoiceplane-fpm 1.7

InvoicePlane 1.7.2 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

Run `invoiceplane-setup` with the same image as an init container or a Job: it makes or updates the tables and the first administrator. The setup pages are switched off.

| Path / variable | What |
|---|---|
| `/var/invoiceplane` | Files of the customers, templates: needs a volume |
| `IP_URL` | Public address |
| `DB_HOSTNAME`, `DB_PORT`, `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD` | MySQL or MariaDB |
| `ENCRYPTION_KEY` | `base64:` and 32 random bytes in base64: keep it, it encrypts data |
| `DEFAULT_ADMIN_EMAIL`, `DEFAULT_ADMIN_NAME`, `DEFAULT_ADMIN_PASSWORD` | For `invoiceplane-setup` |

Any other setting of `ipconfig.php` can be given as a variable with the same name.
