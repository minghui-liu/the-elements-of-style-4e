"""Import a personal copy of the 82-page Web Capture PDF locally."""
from pathlib import Path
import argparse
import re

import pdfplumber


def convert(path):
    root = Path(__file__).resolve().parent
    refs = root / "skills" / "writing-clearly-and-concisely" / "references"
    book = root / "elements-of-style.md"
    if book.exists() or refs.exists():
        raise SystemExit("Move the previous local export before importing again.")

    with pdfplumber.open(path) as pdf:
        if len(pdf.pages) != 82:
            raise SystemExit("Expected the 82-page fourth edition Web Capture PDF.")
        pages = [p.extract_text() or "" for p in pdf.pages]

    sections = [
        (1, "front-matter"), (5, "foreword"), (7, "introduction"),
        (11, "usage"), (22, "composition"), (36, "form"),
        (40, "words"), (62, "style"), (75, "afterword"),
        (76, "glossary"), (81, "copyright"), (82, "scan-notes"),
    ]
    checks = {11: "Rules of Usage", 22: "Principles of Composition",
              40: "Commonly Misused", 62: "Approach to Style", 76: "Glossary"}
    if any(label not in pages[n - 1] for n, label in checks.items()):
        raise SystemExit("Chapter positions differ from the supported PDF.")

    chapters = {}
    for i, (start, name) in enumerate(sections):
        end = sections[i + 1][0] if i + 1 < len(sections) else 83
        blocks = []
        for n in range(start, end):
            lines = pages[n - 1].splitlines()
            if n == start and lines:
                lines[0] = "# " + lines[0]
            if name in {"usage", "composition", "style"}:
                lines = [re.sub(r"^(\d+\. )", r"## \1", line) for line in lines]
            blocks.append(f"<!-- PDF page {n} -->\n\n" + "  \n".join(lines))
        chapters[name] = "\n\n".join(blocks).strip() + "\n"

    refs.mkdir()
    for name, text in chapters.items():
        (refs / f"{name}.md").write_text(text, encoding="utf-8")
    book.write_text("\n".join(chapters.values()), encoding="utf-8")
    print(f"Exported {len(chapters)} sections and {book.name} locally.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    convert(parser.parse_args().pdf)
