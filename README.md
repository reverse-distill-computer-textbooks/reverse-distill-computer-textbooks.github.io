# reverse-distill-computer-textbooks.github.io

Organization landing page for [reverse-distill-computer-textbooks](https://github.com/reverse-distill-computer-textbooks).

Published at **https://reverse-distill-computer-textbooks.github.io/** from the `main` branch `/` root (`index.html`). The landing page loads `data/catalog.json`, links each companion’s GitHub Pages reader, and shows cover art copied from the local textbook archive (`covers/`).

## Badges

Each catalog entry can carry these optional fields. `review` and `libgen` show as badges on its card and are explained in the page's legend:

- `review`: the companion's review status, one of `human-reviewed`, `human-review-in-progress`, `ai-review` or `slop`. Leave it out when the status is not known yet.
- `pages`: `false` when the companion has no GitHub Pages reader yet. The card then links to the repository on GitHub instead of the reader. Remove the field once Pages is turned on for that repository.
- `libgen`: `true` when the companion's reader can open the reader's own copy of the textbook beside the notes. The copy may be PDF, EPUB or HTML (badge "Bring your own book"). The repositories never ship the book. To add this to a companion, follow [AGENTS.md](AGENTS.md).

The icons are standalone SVGs in `badges/`, so companion READMEs can reuse them.
