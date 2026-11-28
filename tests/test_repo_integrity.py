import re
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")


def test_markdown_relative_links_resolve():
    missing = []
    for md in ROOT.rglob("*.md"):
        if ".git" in md.relative_to(ROOT).parts:
            continue
        text = md.read_text(encoding="utf-8")
        # Remove fenced code blocks so example commands/URLs are not mistaken for links.
        text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for raw in LINK_RE.findall(text):
            target = raw.strip().split()[0].strip("<>")
            if not target or target.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
                continue
            path_part = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not path_part:
                continue
            resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                missing.append(f"{md.relative_to(ROOT)} -> {target}")
    assert not missing, "Broken relative Markdown links:\n" + "\n".join(missing)


def test_svg_assets_are_well_formed_xml():
    svgs = list(ROOT.rglob("*.svg"))
    assert svgs, "Expected at least one SVG asset"
    for svg in svgs:
        ET.parse(svg)


def test_citation_names_the_repository_owner_correctly():
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert 'family-names: "Lenka"' in citation
    assert 'given-names: "Nirmalya"' in citation
    assert "Shubham" not in citation
