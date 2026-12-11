# reverse-distill-computer-textbooks.github.io

Organization landing page for [reverse-distill-computer-textbooks](https://github.com/reverse-distill-computer-textbooks).

Published at **https://reverse-distill-computer-textbooks.github.io/** from the `main` branch `/` root (`index.html`). The landing page loads `data/catalog.json`, links each companion’s GitHub Pages reader, and shows cover art copied from the local textbook archive (`covers/`).

## Badges

Each catalog entry can carry two optional fields, shown as badges on its card and explained in the page's legend:

- `review`: the companion's review status, one of `human-reviewed`, `human-review-in-progress`, `ai-review` or `slop`. Leave it out when the status is not known yet.
- `libgen`: `true` when the companion's reader can open the reader's own copy of the textbook beside the notes. The repositories never ship the PDF.

The icons are standalone SVGs in `badges/`, so companion READMEs can reuse them.
