# step-ca 0.31

step-ca 0.31.0, private certificate authority with ACME (Smallstep). It's the project's own release program, checked against its published checksum, on Red Hat's empty hardened base. No shell, no package manager; runs as any UID with a read-only root.

The `step` command line is included. Create the authority once (it writes to `/home/step`), then start the server:

```sh
podman run --rm -v step:/home/step -v ./password:/etc/step-ca/password --entrypoint step quay.io/hygorhernane/step-ca \
  ca init --name "Lab CA" --dns ca.example.com --address :9000 --provisioner admin \
  --password-file /etc/step-ca/password --provisioner-password-file /etc/step-ca/password --deployment-type standalone --acme
```

| Path / port | What |
|---|---|
| `/home/step` | Keys, configuration and the certificate database: needs a volume, and a backup |
| `/etc/step-ca/password` | Password of the intermediate key, from a Secret |
| 9000 | HTTPS API and ACME (`/health`): use a passthrough Route |
