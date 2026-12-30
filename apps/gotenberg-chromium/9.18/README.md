# gotenberg-chromium (Gotenberg 9.18, Chromium variant)

[Gotenberg](https://gotenberg.dev): an HTTP API on port 3000 that converts HTML, Markdown and web pages to PDF
with headless Chromium, and merges, splits and edits PDFs. Built from the v9.18.1 source tag (commit checked, Go
modules verified) with Go 1.27.5 (checksum pinned); `tini` from source reaps Chromium's leftover processes.

UBI 10 minimal, with every system library from UBI (no EPEL). Chromium is the Chromium project's headless shell as
Google builds it for Chrome for Testing (Chromium licence), SHA-256 pinned for amd64 and arm64. Fonts: the set
LibreOffice bundles (Liberation, Carlito, Caladea, DejaVu, Noto), plus Noto CJK and Noto Color Emoji, all from
signed or pinned releases. Any UID, no capabilities, read-only root (`/tmp` writable, e.g. an `emptyDir`).

```sh
curl -F files=@index.html http://gotenberg:3000/forms/chromium/convert/html -o out.pdf
curl -F files=@a.pdf -F files=@b.pdf http://gotenberg:3000/forms/pdf/merge -o merged.pdf
```

Settings are Gotenberg's own flags (`args`), e.g. openDesk's `--chromium-disable-javascript`. Health: `/health`.
Office files (Word, Excel...) need the full [gotenberg](../../gotenberg/9.18) image.
