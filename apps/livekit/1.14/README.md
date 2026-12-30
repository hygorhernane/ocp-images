# livekit 1.14

LiveKit server 1.14 (WebRTC media server; built from source with a current Go) on Red Hat's hardened static image (no shell). HTTP and signalling
on 7880, RTC on 7881/TCP and 7882/UDP. Mount your config (it holds API keys: use a Secret) at
`/etc/livekit/livekit.yaml`; the one in the image is an example. Any UID, read-only root.

On Kubernetes set `enableServiceLinks: false` in the pod: a Service named `livekit` makes Kubernetes add
`LIVEKIT_PORT=tcp://...`, which LiveKit reads as its own port setting and stops.
