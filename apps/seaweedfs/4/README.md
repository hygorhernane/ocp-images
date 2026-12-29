# seaweedfs 4

SeaweedFS 4 (release binary, SHA-256 checked) on UBI 10 minimal: by default one server with master, volume, filer
and S3 API (port 8333), data in `/data`. Volumes are 256 MB so a small disk still has room for the 7 volumes
SeaweedFS creates per bucket; on large disks raise `-master.volumeSizeLimitMB`. Any UID, read-only root.
