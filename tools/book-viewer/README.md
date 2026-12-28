# book-viewer

Shared "Show original" viewer for companion readers: a reader's own PDF, DjVu, EPUB or single-file HTML textbook beside the notes. `install.py` copies it into a companion. The procedure, including the section mapping, is in [../../AGENTS.md](../../AGENTS.md).

- `textbook.js`, `textbook.css`: the viewer. EPUB and HTML render in a frame that cannot run scripts.
- `textbook_map.py`: reads tables of contents and writes and verifies `data/textbooks.json`.
- `vendor/pdfjs/`: PDF.js with its license files, copied from the `digital_design` companion.
- `vendor/djvu/`: DjVu.js (GPL version 2, unlike PDF.js), loaded only when a DjVu edition is opened; origin in `SOURCE.md`.
