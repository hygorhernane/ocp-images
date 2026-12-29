# clamav 1.4

ClamAV 1.4 LTS (from EPEL) on UBI 10: `clamd` (scanner, TCP 3310) and `freshclam` (signature updates). Signatures in
`/var/lib/clamav` (a volume shared by both). Any UID, read-only root.

| Command | Runs |
|---|---|
| `clamd` (default) | the scanner; waits until signatures exist |
| `freshclam` | the updater, as a daemon |

Run both in one pod sharing `/var/lib/clamav`. The first download is about 300 MB; clamd is ready a few minutes
after the first start. Pair with [clamav-icap](../../clamav-icap/0.6) for ICAP scanning.
