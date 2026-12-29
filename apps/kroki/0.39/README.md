# kroki 0.39

Kroki 0.39.0, draws diagrams from text: PlantUML, C4, GraphViz, D2 and Structurizr, on UBI 10 with OpenJDK 21 and GraphViz. It's the project's own release, checked against its checksum. No package manager; runs as any UID with a read-only root (`/tmp` must be writable: an emptyDir).

`POST /plantuml/svg` with the text of the diagram gives a picture. Moodle, BookStack, Wiki.js, GitLab, AsciiDoc and others can use it.

| Port / variable | What |
|---|---|
| 8000 | API (`/health`) |
| `KROKI_SAFE_MODE` | `secure` (default): diagrams cannot read files or other addresses |
| `KROKI_MERMAID_HOST`, `KROKI_BPMN_HOST`, `KROKI_EXCALIDRAW_HOST` | Kroki's helper services for these three languages; without them the rest works |

In this image: PlantUML, C4, GraphViz, D2 and Structurizr. The languages that Kroki draws with other programs (Ditaa, Svgbob, Pikchr, WaveDrom, Vega and so on) are not included. Each PlantUML or C4 picture starts a Java program and takes about a second.
