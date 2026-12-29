# tika 4.3

Apache Tika 4.3.0, reads the text and the metadata out of documents: PDF, Office, mail and hundreds of other formats, on Red Hat's hardened OpenJDK 21. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

`PUT /tika` with a document gives its text, `PUT /meta` its metadata, `PUT /rmeta` both as JSON. Nextcloud's full-text search, Solr, Alfresco and others use it.

The server works in a second Java process and starts it again when a broken document makes it hang. Give the pod at least 1 GiB of memory and a large `/tmp`: uploads are kept there while they are read.

A settings file: mount it and set the arguments to `-h 0.0.0.0 -p 9998 -c /etc/tika/tika-config.json`. No text recognition for scanned pages: Tesseract is not in the image. There is no login: keep the port inside the cluster.
