"""Check local inline links in the entry points and coverage of topic READMEs."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "conjectures/README.md"
TOPICS = sorted(INDEX.parent.glob("*/README.md"))
PAGES = [
    ROOT / "README.md",
    ROOT / "CONTRIBUTING.md",
    ROOT / "catalog/RESULTS.md",
    ROOT / "catalog/PROOF_GUIDE.md",
    ROOT / "catalog/SPORADIC_TOWERS.md",
    INDEX,
    *TOPICS,
]


def headings(path):
    """Handle plain Markdown headings used by the navigation links."""
    for title in re.findall(r"^#+ +(.+)$", path.read_text(encoding="utf-8"), re.M):
        yield re.sub(r"[^\w -]", "", title.lower()).strip().replace(" ", "-")


def main():
    errors = []
    indexed = set()
    count = 0
    for page in PAGES:
        in_math = False
        for number, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip() == "$$":
                in_math = not in_math
                continue
            if in_math:
                continue
            for href in re.findall(r"\[[^\]\n]*\]\(([^)]+)\)", line):
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                path = (page.parent / unquote(url.path)).resolve() if url.path else page
                count += 1
                if not path.is_relative_to(ROOT) or not path.exists():
                    reason = "missing local target"
                elif (
                    url.fragment
                    and path.suffix == ".md"
                    and unquote(url.fragment) not in headings(path)
                ):
                    reason = "missing heading"
                else:
                    if page == INDEX:
                        indexed.add(path)
                    continue
                errors.append(f"{page.relative_to(ROOT)}:{number} {reason} {href}")
    topics = set(TOPICS)
    for path in sorted(topics - indexed):
        errors.append(f"Add {path.relative_to(ROOT)} to conjectures/README.md")
    if errors:
        raise SystemExit("\n".join(errors))
    print(
        f"Checked {count} local links across {len(PAGES)} pages and {len(topics)} indexed topics."
    )


if __name__ == "__main__":
    main()
