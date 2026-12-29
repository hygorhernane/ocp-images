# self-service-password-fpm 1.8

Self Service Password 1.8.2 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

For the accounts in 389 Directory Server, OpenLDAP, Red Hat Identity Management or Active Directory. No database and no volume. The project publishes no checksum; the SHA-256 pinned here is of the file on its site. Smarty 4.6.5, which makes the pages, is pinned too.

| Variable / path | What |
|---|---|
| `LDAP_URL` | `ldaps://ldap.example.com` |
| `LDAP_BINDDN`, `LDAP_BINDPW` | An account that may look for people |
| `LDAP_BASE`, `LDAP_LOGIN_ATTRIBUTE` | Where the people are; `uid` or `sAMAccountName` |
| `LDAP_TYPE` | `openldap` or `activedirectory` |
| `KEYPHRASE` | Long random text: needed, the reset links are protected with it |
| `RESET_URL`, `MAIL_FROM`, `MAIL_SMTP_HOST`, `MAIL_SMTP_PORT` | Reset by e-mail |
| `SSP_LANG`, `PWD_MIN_LENGTH` | Language; shortest password |
| `/etc/self-service-password/config.inc.local.php` | All other settings: mount your own over it, from a Secret |

With more than one replica, keep the reset links in Redis (`$cache_type = "Redis"`).
