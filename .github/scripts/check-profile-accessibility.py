"""Check selected editorial accessibility conventions, not WCAG conformance."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
READMES = {
    "README.md": ("english", "en"),
    "README.pt.md": ("português", "pt"),
    "README.es.md": ("español", "es"),
}
DARK = "(prefers-color-scheme: dark)"
LIGHT = "(prefers-color-scheme: light)"
MOBILE = "(max-width: 767px)"


class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []
        self.pictures = []
        self.picture = None

    def handle_starttag(self, tag, attrs):
        if tag == "picture":
            self.picture = []
            self.pictures.append(self.picture)
        if self.picture is not None and tag in {"source", "img"}:
            self.picture.append((tag, dict(attrs)))
        if tag == "img":
            self.images.append(dict(attrs))

    def handle_endtag(self, tag):
        if tag == "picture":
            self.picture = None


def check_picture(picture, sources, fallback):
    errors = []
    actual_sources = [
        (attrs.get("media"), attrs.get("srcset"))
        for tag, attrs in picture if tag == "source"
    ]
    if actual_sources != sources or not picture or picture[-1][0] != "img":
        errors.append(f"Incorrect source order or missing final fallback for {fallback}")
    if [attrs.get("src") for tag, attrs in picture if tag == "img"] != [fallback]:
        errors.append(f"Expected one fallback image: {fallback}")
    for asset in sorted({fallback, *(asset for _, asset in sources)}):
        if not (ROOT / asset).is_file():
            errors.append(f"Missing image asset: {asset}")
    return errors


def check(path, anchor, language):
    content = path.read_text(encoding="utf-8")
    errors = []
    parser = Images()
    parser.feed(content)
    for img in parser.images:
        if not (img.get("alt") or "").strip():
            errors.append("HTML image without a descriptive alt attribute")
    for alt in re.findall(r"!\[([^\]]*)\]\(", content):
        if not alt.strip():
            errors.append("Markdown image without alternative text")
    headings = [len(h) for h in re.findall(r"^(#{1,6})\s+", content, re.M)]
    if headings.count(1) != 1 or not headings or headings[0] != 1:
        errors.append("Expected one initial level-one heading")
    if any(b > a + 1 for a, b in zip(headings, headings[1:])):
        errors.append("Skipped heading level")
    if f"(ACCESSIBILITY.md#{anchor})" not in content:
        errors.append("Missing language-specific accessibility statement link")
    brand = "assets/brand/ro-architect-mark"
    chart = f"assets/profile/software-architecture-in-practice.{language}"
    if len(parser.pictures) != 2:
        errors.append("Expected a logo picture followed by an infographic picture")
    else:
        logo, infographic = parser.pictures
        errors.extend(check_picture(logo, [
            (DARK, f"{brand}.dark.svg"),
            (LIGHT, f"{brand}.light.svg"),
        ], f"{brand}.light.svg"))
        errors.extend(check_picture(infographic, [
            (f"{MOBILE} and {DARK}", f"{chart}.mobile.dark.png"),
            (MOBILE, f"{chart}.mobile.light.png"),
            (DARK, f"{chart}.desktop.dark.png"),
            (LIGHT, f"{chart}.desktop.light.png"),
        ], f"{chart}.desktop.light.png"))
    after_infographic = content.rsplit("</picture>", 1)[-1]
    if not re.match(r"\s*</p>\s*\n\s*\w", after_infographic):
        errors.append("Missing visible infographic description")
    return errors


def main():
    failed = False
    for filename, (anchor, language) in READMES.items():
        for error in check(ROOT / filename, anchor, language):
            print(f"{filename}: {error}", file=sys.stderr)
            failed = True
    if not failed:
        print("Profile accessibility conventions passed (not a WCAG audit).")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
