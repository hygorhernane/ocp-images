# adminer-fpm 6.3

Adminer 6.3.4 on our hardened PHP-FPM 8.5: no shell, no package manager, any UID, read-only root (`/tmp` must be writable). It answers FastCGI on 9000: run the generic `nginx` image beside it with `nginx-site.conf` and the code mounted from this image at `/app` (image volume).

No settings and no volume. Everyone who reaches the page can try to log in to any database the pod can reach: put a login in front (`oauth2-proxy`) and a NetworkPolicy around it, or only use `oc port-forward`.
