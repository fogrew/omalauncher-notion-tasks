"""Validate a stable widget release and print its GitHub release notes."""
from datetime import date
from pathlib import Path
import re
import sys

NUMBER = r"(?:0|[1-9][0-9]*)"
VERSION = rf"{NUMBER}\.{NUMBER}\.{NUMBER}"


def notes(tag, widget, changelog):
    if not re.fullmatch("v" + VERSION, tag):
        raise ValueError("Expected a stable tag such as v1.2.3")
    meta = re.search(r"(?ms)^\s*meta\s*\{(.*?)^\s*\}", widget)
    versions = re.findall(r'(?m)^\s*version:\s*"([^"]+)"', meta[1] if meta else "")
    if versions != [tag[1:]]:
        raise ValueError("Tag must match the widget meta.version")

    sections = re.split(r"(?m)^## +(.+)$", changelog)
    if sections[1:2] != ["[Unreleased]"]:
        raise ValueError("Start the changelog with ## [Unreleased]")
    releases = []
    for heading, body in zip(sections[3::2], sections[4::2]):
        match = re.fullmatch(rf"\[({VERSION})\] - (\d{{4}}-\d{{2}}-\d{{2}})", heading)
        if not match:
            raise ValueError(f"Bad release heading: {heading}")
        date.fromisoformat(match[2])
        version = tuple(map(int, match[1].split(".")))
        if releases and version >= releases[-1][0]:
            raise ValueError("List unique releases in descending version order")
        body = re.split(r"(?m)^\[.+?\]:\s+", body, maxsplit=1)[0].strip()
        if not re.search(r"(?m)^- +\S", body):
            raise ValueError(f"Missing changes for {heading}")
        releases.append((version, match[1], body))
    if not releases or releases[0][1] != tag[1:]:
        raise ValueError("Tag must match the latest dated changelog entry")
    return releases[0][2]


if __name__ == "__main__":
    try:
        print(notes(sys.argv[1], Path("25-notion-tasks.owl").read_text(),
                    Path("CHANGELOG.md").read_text()))
    except ValueError as error:
        sys.exit(str(error))
