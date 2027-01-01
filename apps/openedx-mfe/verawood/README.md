# openedx-mfe verawood

The newer pages of Open edX, release Verawood.2: sign-in, account, profile, learner dashboard, courses, discussions, grades, messages, course editor, administration, catalogue, plus the shared site with the instructor's dashboard and notifications. Static files on our nginx (Red Hat Hardened Images). No shell; runs as any UID with a read-only root (`/tmp` must be writable).

Every page is built from its own repository at the commit in `pages.txt`, with all translations. No address is built in: the pages ask `/api/mfe_config` on their own address, and nginx passes that on to the LMS. So one image fits every site.

Port 8080, health check `/healthz`. Mount your own `/etc/nginx/openedx/site.conf`:

```nginx
upstream openedx_lms    { server lms:8000; }
upstream openedx_search { server meilisearch:7700; }
map "" $openedx_lms_host   { default learn.example.org; }
map "" $openedx_lms_url    { default https://learn.example.org; }
map "" $openedx_studio_url { default https://studio.learn.example.org; }
map "" $openedx_outside_hosts { default ""; }   # or "https://www.youtube.com https://i.ytimg.com"
```

`/meilisearch/` passes only searches on, with the visitor's own short-lived key; nothing else of the search engine can be reached.

Nothing comes from other companies' servers: MathJax, Open Sans, the program for PDF files and the logo in the footer are in the image (`external.txt`, served at `/external/`), and the content policy lets browsers load only from this site, its LMS and its Studio. `$openedx_outside_hosts` adds more.

The platform is the image [openedx](../../openedx/verawood). The Helm chart [openedx](https://github.com/hygorhernane/ocp-charts/tree/main/charts/openedx) puts everything together.

Licence of the pages: AGPL-3.0. The rest of this folder is Apache-2.0 like the repository.
