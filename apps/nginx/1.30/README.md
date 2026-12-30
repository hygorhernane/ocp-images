# nginx 1.30

nginx 1.30 from Red Hat's hardened image (`hi/nginx`, no shell), set up for containers: listens on 8080, `/healthz` for probes, status page on
8081, logs to the container output, writable paths in `/tmp`, redirects kept relative (`absolute_redirect off`) so
they keep the public https address behind an OpenShift Route. Any UID, read-only root.

Used in front of every PHP app in this catalog: the app's site file goes in `/etc/nginx/conf.d/default.conf`, and
the app's code is read straight from the app image with a Kubernetes image volume (`volumes: - image:`), so there
is one generic web image instead of one per app.

```sh
podman run -d -p 8080:8080 quay.io/hygorhernane/nginx:1.30
curl localhost:8080/healthz
```
