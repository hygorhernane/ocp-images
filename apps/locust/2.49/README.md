# locust 2.49

Locust 2.49.0, tests how many people a website can take, with scripts in Python, on Red Hat's hardened Python 3.13. It's the project's own package, checked against its checksum; the other packages have fixed versions. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

Try the enrolment page with a thousand people before the day it opens. Test only websites that are yours or where you have the owner's permission.

| Path / port / variable | What |
|---|---|
| `/etc/locust/locustfile.py` | What the people do: mount it from a ConfigMap. The image brings a small example |
| `LOCUST_HOST` | The website to test |
| `LOCUST_USERS`, `LOCUST_SPAWN_RATE`, `LOCUST_RUN_TIME`, `LOCUST_HEADLESS` | For a run without the web page, in a Job |
| 8089 | Web page: start, stop, numbers |
| 5557 | More pods: one with `--master`, the others with `--worker --master-host <service>` |

The web page has no login: don't give it a Route, use `oc port-forward`.
