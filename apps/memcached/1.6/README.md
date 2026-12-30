# memcached 1.6

memcached from Red Hat's hardened image (`hi/memcached`), port 11211. Any UID, read-only root. Arguments after the image name go to memcached
(for example `-m 256` for 256 MB).

```sh
podman run -d -p 11211:11211 quay.io/hygorhernane/memcached:1.6 -m 128
```
