# SPDX-License-Identifier: AGPL-3.0-only
"""Start command of the image, because it has no shell.

openedx lms | studio                  the two sites, on port 8000
openedx lms-worker | studio-worker    their background workers
openedx setup [--demo]                first run and upgrades: waits for the databases, migrates, creates what is missing
openedx manage lms|cms <command> ...  Open edX's own management commands
openedx wait                          ends when the setup with the same OPENEDX_SETUP_ID has finished
openedx alive                         for the workers' health check
"""
import os
import sys
import time

STATIC = "/opt/openedx/static"
BEAT = os.environ.get("OPENEDX_SCRATCH", "/tmp/openedx") + "/worker-beat"
QUEUES = {"lms": ("default", "high", "high_mem"), "cms": ("default", "high", "low")}


def variant(name):
    os.environ.update(SERVICE_VARIANT=name, DJANGO_SETTINGS_MODULE=f"{name}.envs.ocp")
    os.environ["LMS_CFG" if name == "lms" else "CMS_CFG"] = ""   # made in memory by openedx_ocp.config


def site(name):
    from . import config
    variant(name)
    os.environ["OPENEDX_ROLE"] = "web"
    media = config.MEDIA_ROOT
    os.makedirs(media, exist_ok=True)
    args = ["granian", "--interface", "wsgi", "--host", "::" if os.path.exists("/proc/net/if_inet6") else "0.0.0.0", "--port", "8000", "--workers", os.environ.get("OPENEDX_WORKERS", "2"),
            # One request at a time in each process: parts of Open edX keep state per process.
            "--blocking-threads", "1", "--backlog", "512", "--respawn-failed-workers", "--workers-kill-timeout", "30",
            "--workers-max-rss", os.environ.get("OPENEDX_WORKER_MAX_MB", "1200"),
            "--static-path-route", "/static", "--static-path-mount", STATIC, "--static-path-route", "/media", "--static-path-mount", media, "--static-path-expires", "86400"]
    if config.flag("OPENEDX_ACCESS_LOG", True):
        args.append("--access-log")
    if config.flag("OPENEDX_METRICS"):
        args += ["--metrics", "--metrics-address", "0.0.0.0", "--metrics-port", "9090"]
    os.execvp(args[0], [*args, f"{name}.wsgi:application"])


def worker(name):
    variant(name)
    os.environ["OPENEDX_ROLE"] = "worker"
    queues = os.environ.get("OPENEDX_WORKER_QUEUES") or ",".join(f"edx.{name}.core.{q}" for q in QUEUES[name])
    os.execvp("celery", ["celery", f"--app={name}.celery", "worker", "--loglevel", os.environ.get("OPENEDX_LOG_LEVEL", "INFO"), "--hostname", f"{name}@%h", "--queues", queues,
                         "--concurrency", os.environ.get("OPENEDX_WORKERS", "2"), "--max-tasks-per-child", "100", "--without-gossip", "--without-mingle"])


def alive():
    """The worker touches a file every time it reports to the queue; older than two minutes means it is stuck."""
    try:
        age = time.time() - os.stat(BEAT).st_mtime
    except FileNotFoundError:
        sys.exit("no sign of life from the worker yet")
    sys.exit(0 if age < 120 else f"last sign of life {age:.0f} seconds ago")


def main():
    args = sys.argv[1:]
    what = args[0] if args else ""
    if what in ("lms", "studio"):
        site("lms" if what == "lms" else "cms")
    elif what in ("lms-worker", "studio-worker"):
        worker("lms" if what == "lms-worker" else "cms")
    elif what == "alive":
        alive()
    elif what == "wait":
        from . import setup
        setup.wait_for_setup()
    elif what == "setup":
        from . import setup
        setup.main(args[1:])
    elif what == "manage" and len(args) > 2 and args[1] in ("lms", "cms"):
        variant(args[1])
        os.chdir("/opt/openedx/platform")
        os.execv(sys.executable, [sys.executable, "manage.py", args[1], *args[2:]])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
