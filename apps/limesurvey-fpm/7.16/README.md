# limesurvey-fpm 7.16

LimeSurvey 7.16 (online surveys) on [php-fpm](../../php-fpm/8.5) (Red Hat's hardened PHP-FPM 8.5; no shell, the start-up script is PHP). FastCGI on 9000; nginx in front with
[nginx-site.conf](nginx-site.conf). Code is read-only; uploads, temp files, config and the encryption keys
(`security.php`) live in `/var/limesurvey` (back it up). Settings come from `LIMESURVEY_*` variables, each also
read from `<NAME>_FILE`. Tables use InnoDB. Install with:

```sh
php application/commands/console.php install <admin-user> <password> <name> <email>
```

LimeSurvey's secure cookies need HTTPS: an OpenShift Route, or `X-Forwarded-Proto: https` for a local test.
