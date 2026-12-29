# haproxy 3.0

HAProxy 3.0 from UBI 10, with the file capability removed so it runs as any UID without extra permissions (bind
ports above 1024). The sample config answers `/healthz` on 8080; mount your own at `/etc/haproxy/haproxy.cfg`.
Read-only root.
