# humhub-fpm 1.19

HumHub 1.19.6 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

The first visit creates the tables and the administrator, or do it with the same image, in this order: `php protected/yii installer/install-db`, `php protected/yii installer/write-site-config "Intranet" intranet@example.com`, `php protected/yii installer/create-admin-account ana ana@example.com <password>`. After a new version: `php protected/yii migrate/up --includeModuleMigrations=1 --interactive=0`.

| Path / variable | What |
|---|---|
| `/var/humhub` | `uploads`, `protected/modules` (from the marketplace), `protected/config`, `themes`, `assets`: needs a volume, mounted in nginx too |
| `HUMHUB_CONFIG__COMPONENTS__DB__DSN` | `mysql:host=db;dbname=humhub`, with `HUMHUB_CONFIG__COMPONENTS__DB__USERNAME` and `__PASSWORD` |
| `HUMHUB_CONFIG__COMPONENTS__CACHE__CLASS`, `__SESSION__CLASS`, `__REDIS__...` | Valkey or Redis: needed for more than one replica |
| `HUMHUB_FIXED_SETTINGS__BASE__MAILER_TRANSPORT_TYPE=dsn`, `HUMHUB_FIXED_SETTINGS__BASE__MAILER_DSN` | Mail |

Regular work: a CronJob every minute with `php protected/yii cron/run`, and `php protected/yii queue/run`.
