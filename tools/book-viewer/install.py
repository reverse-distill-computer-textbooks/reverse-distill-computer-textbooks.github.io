"""Copy the book viewer into a companion repository.

Run: uv run tools/book-viewer/install.py ../reverse-distill-computer-textbooks-repos/<slug>
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
repo = Path(sys.argv[1]).resolve()
if not (repo / ".git").exists():
    raise SystemExit(f"{repo} is not a repository")

for source, target in (("textbook.js", "assets/textbook.js"), ("textbook.css", "assets/textbook.css"),
                       ("textbook_map.py", "scripts/textbook_map.py"), ("vendor/pdfjs", "assets/vendor/pdfjs"),
                       ("vendor/djvu", "assets/vendor/djvu")):
    destination = repo / target
    destination.parent.mkdir(parents=True, exist_ok=True)
    if (HERE / source).is_dir():
        shutil.copytree(HERE / source, destination, dirs_exist_ok=True)
    else:
        shutil.copyfile(HERE / source, destination)
    print("copied", target)

ignore = repo / ".gitignore"
text = ignore.read_text(encoding="utf-8") if ignore.exists() else ""
if "/textbooks" not in text.split():
    ignore.write_text(text + ("" if not text or text.endswith("\n") else "\n") + "/textbooks\n", encoding="utf-8")
    print("ignored /textbooks")
