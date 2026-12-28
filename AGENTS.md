# Agent guide: reverse-distill-computer-textbooks landing page

This repository is the organization landing page (`index.html`, `data/catalog.json`, `badges/`, `covers/`) and the home of tools shared by the companion repositories. It is published by GitHub Pages: never add book files, extracts or other copyrighted text here.

Companion checkouts live beside this one in `../reverse-distill-computer-textbooks-repos/<slug>/`, local textbooks in `../textbooks/<BookName>/` (see the `AGENTS.md` there). Read a companion's own instructions before editing it, and work on a feature branch there.

## Linking study notes to the textbook

Result: **Show original** in the companion's reader opens the local copy (PDF, DjVu, EPUB or HTML) beside the notes and follows the section being read. The reference implementation is `rust_programming_language`. Reuse [tools/book-viewer](tools/book-viewer/); do not write another viewer.

1. **Look at the books.** List every edition and format in `../textbooks/<BookName>/`. Confirm edition and year from inside each file, not the file name. Check the text for damage (`â€`, `Ã©`, `youâ€™ll` mean double-encoded UTF-8; see "Repairing mojibake").
2. **Link them in.** From PowerShell, in the companion root (a junction, not a copy):
   `New-Item -ItemType Junction -Path textbooks -Target B:\ai_engineer\textbooks\<BookName>`
3. **Install the viewer.** From this repository:
   `uv run tools/book-viewer/install.py ../reverse-distill-computer-textbooks-repos/<slug>`
   It copies `assets/textbook.js`, `assets/textbook.css`, vendored PDF.js and DjVu.js, `scripts/textbook_map.py`, and ignores `/textbooks`. Fix viewer bugs in `tools/` and reinstall; do not let copies drift.
4. **Wire the reader** (the parts that differ per companion; copy from `rust_programming_language/index.html`):
   - load `assets/textbook.css` after the reader's own styles, and `assets/textbook.js` before the reader script;
   - add `#toggle-browse` and `#toggle-textbook` to `<header>`, and `<section id="textbook">` as the last child of `.layout`, with the same ids and classes;
   - call `window.textbook.init()` once, and `window.textbook.follow(documentName, sectionAnchor)` after each navigation and after scrolling (debounced).
   A reader whose markup differs greatly (no `.layout` grid, or an existing PDF viewer such as `digital_design`) needs its CSS adapted; check before installing over files of the same name.
5. **Write `scripts/build_textbook_map.py`.** Copy the one in `rust_programming_language`. It declares `EDITIONS`, reads each book with `read_pdf`, `read_epub`, `read_html`, and maps every note document and every `##` heading to `[location per edition]`, `null` when an edition does not cover it. Start from the books' own tables of contents:
   - Map by chapter and section *number*, not by title. Write the renumbering between editions as one function (chapters inserted, unnumbered sections that shift the index).
   - Override the exceptions explicitly: tutorial chapters without numbered sections, merged or split sections, appendices, and material the notes add that no book covers.
   - The readers in `textbook_map.py` assume particular outline shapes (`Chapter N:` PDF bookmarks, No Starch EPUB file names, numbered `<h1 id>` HTML). Adapt them for another publisher. A scanned PDF without bookmarks needs pages read from the contents pages and checked against the scan.
   - A page without a side column (a catalog, as in `compilers_principles_techniques_and_tools`): wrap `main` and `#textbook` in `div.layout`, override the grid to two columns, hide `#toggle-browse` with CSS (the script needs the element), and reset any global `section` padding on `.textbook`.
   - A DjVu edition takes `"type": "djvu"` and 1-based page targets like a PDF; the verify table shows only page numbers, so check them against its text (`.md` beside it, or OCR). An edition that reprints another typesetting can be mapped by a fixed page offset, checked against the text.
6. **Run it and read the whole table.** `uv run scripts/build_textbook_map.py` (add `UV_SYSTEM_CERTS=1` if the package download fails on certificates). It prints the heading each target lands on and fails on a missing one. A target that exists can still be the wrong one: compare every row with its note heading. For PDFs the table shows only page numbers, so spot-check them with `pdftotext -f N -l N`.
7. **Test in a browser**, desktop and narrow, over HTTP (local nginx: `http://localhost/ai_engineer/reverse-distill-computer-textbooks-repos/<slug>/`): each edition, Previous/Next, a section link, scrolling, an unmapped section, Hide browse, Hide original. A `.mjs` file served as `text/plain` breaks PDF.js. After a server fix, clear the browser cache.
8. **Document and flag it.** Add the file names to the companion's README, set `"libgen": true` in `data/catalog.json`, and confirm `git status` there shows no book file.

### Repairing mojibake

Reverse the double encoding run by run, so that correct characters survive: replace each run matching `[\x80-\xff]+` with `run.encode("latin-1").decode("utf-8")`, keeping the run when that raises `UnicodeError`. Use `cp1252` if the damage shows as `â€™`. Count leftovers afterwards, and review the diff in the `textbooks` repository.

## Writing study notes

**Reader:** a college computer science student taking a course that uses the book as its textbook. **Bar:** the student can learn everything in the course from the notes alone. The textbook is there for reference; a note never says "see the book" in place of an explanation.

**Priority: why and when before how.** Most textbooks predate AI coding assistants and spend their pages on how to write the code. An AI can write the implementation; the student's job is to know what to ask for and to judge what comes back. For every concept, answer:

1. **What problem** was this invented to solve? Show the failure that happens without it: broken code, a bug, a cost.
2. **Why this design?** The alternatives, including what earlier languages or systems do, and why they were not chosen.
3. **What does it cost?** The trade-off: performance, complexity, flexibility, compile time, learning curve.
4. **When to use it, and when not to.** A decision rule, a table or a short flowchart, with the common wrong choice named.

Then give the **how**: enough syntax and semantics to read code, review AI-written code and predict its behavior, with one small example per idea. Do not drop mechanics; compress them.

**Coverage**
- Use the book's table of contents and subsection headings as the checklist. Every concept, rule, pitfall and running example is explained, including the chapter's project.
- Add what a student needs that the book assumes or predates, marked as such. State the language or standard version the notes describe.

**Specific, not generic**
- No fixed template repeated under every heading, and no comparison paragraph that would fit under any other section. If a sentence could be pasted into another chapter unchanged, delete it.
- Name concrete things: the error code, the type, the cost, the situation.
- For a compile-time or runtime rule, show the code that breaks it and explain the diagnostic.

**Shape of a chapter**
1. One paragraph: the problem the chapter is about and what the student can decide afterwards.
2. Numbered `##` sections matching the book's, with `###` subsections. The textbook viewer follows `##` headings, so after changing them rerun `build_textbook_map.py`.
3. `## Exam practice and answers`: questions that need reasoning (why, which one and why, what does this print, fix this), with full answers. End with "questions to ask when reviewing AI-written code" where it helps.

**Experiments with AI, not typing practice.** Do not expect the student to type examples in by hand: they will have an AI compile and run them. Playing with a concept is still how it sticks, so every chapter has an `### Experiments to run with your AI` subsection just before the exam practice (an `###`, so the textbook mapping is unaffected). Each experiment gives a prompt the student can paste, asks them to **predict the outcome first**, and says what to look for: break a rule and read the diagnostic, change one design choice and compare, measure a claimed cost, or ask the AI for an implementation and review it against the chapter. Do not tell the student to type code in.

**Original work:** write in your own words with your own examples and diagrams. Never copy or closely paraphrase the book's prose, figures, listings or exercises.

**Verify:** compile and run the examples (the companion's checker, for example `uv run scripts/check_notes.py`). Code meant to fail is marked so the checker does not run it (`rust,compile_fail`), and its stated error is checked. Report what was and was not compiled. Notes written by AI stay marked as not yet human reviewed until the owner says otherwise.

## Check note quality while mapping

Mapping shows how well the notes cover the book. Before declaring a companion done, compare them chapter by chapter: prose words against the book, the book's subsection headings and key terms against the notes, and how much is generic commentary. If whole topics or a chapter's central example are missing, tell the owner with the numbers. Do not rewrite notes unasked. Rewrites follow "Writing study notes" above.
