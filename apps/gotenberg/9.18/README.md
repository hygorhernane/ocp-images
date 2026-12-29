# gotenberg (Gotenberg 9.18, full)

[Gotenberg](https://gotenberg.dev): an HTTP API on port 3000 that converts HTML, Markdown and web pages (headless
Chromium) and Office documents (LibreOffice 26.8, through Gotenberg's `lok` helper and LibreOfficeKit) to PDF, and
merges, splits and edits PDFs. Gotenberg v9.18.0 and lok v0.0.25 are built from their source tags (commits checked,
Go modules verified, Go toolchain checksum pinned).

UBI 10 minimal, with every system library from UBI (no EPEL):
- **Chromium:** the Chromium project's headless shell as Google builds it for Chrome for Testing (Chromium licence),
  SHA-256 pinned for amd64 and arm64.
- **LibreOffice:** The Document Foundation's official RPMs (RHEL 10 has no LibreOffice), signature checked and SHA-256
  pinned. Writer, Calc, Impress, Draw, Math, PDF import; English, Spanish and French dictionaries. Its desktop-only
  plugins (GTK, GStreamer, Qt media, Java bean) are removed; the build fails if any remaining library is missing.
- **Fonts:** LibreOffice's set (Liberation, Carlito, Caladea, DejaVu, Noto...), Noto CJK, Noto Color Emoji.

Any UID, no capabilities, read-only root (`/tmp` writable). About 1.4 GB; if you only need HTML to PDF, use
[gotenberg-chromium](../../gotenberg-chromium/9.18) (630 MB).

```sh
curl -F files=@report.docx http://gotenberg:3000/forms/libreoffice/convert -o report.pdf
curl -F files=@index.html  http://gotenberg:3000/forms/chromium/convert/html -o page.pdf
curl -F files=@a.pdf -F files=@b.pdf http://gotenberg:3000/forms/pdf/merge -o merged.pdf
```

Settings are Gotenberg's own flags (`args`). Health: `/health` (reports Chromium and LibreOffice).
