#!/usr/bin/env python3
"""Write the release notes of one version from CHANGELOG.md.

The notes are the body of the "## VERSION (YYYY-MM-DD)" section, up to the next
"## " heading.

Run from the repository root: python3 .github/scripts/release-notes.py VERSION OUTPUT
Exits 1, printing a GitHub annotation, when CHANGELOG.md has no section for
VERSION or the section is empty, so a tag without its changelog entry publishes
nothing.
"""

import pathlib
import re
import sys

CHANGELOG = pathlib.Path("CHANGELOG.md")


def section(lines, version):
    """Return the body of VERSION's section, or None when there is none."""
    heading = re.compile(rf"## {re.escape(version)} \(\d{{4}}-\d{{2}}-\d{{2}}\)")
    for index, line in enumerate(lines):
        if heading.fullmatch(line):
            body = []
            for following in lines[index + 1:]:
                if following.startswith("## "):
                    break
                body.append(following)
            return "\n".join(body).strip()
    return None


def main():
    if len(sys.argv) != 3:
        print("usage: release-notes.py VERSION OUTPUT", file=sys.stderr)
        return 2
    version, output = sys.argv[1], pathlib.Path(sys.argv[2])
    notes = section(CHANGELOG.read_text(encoding="utf-8").splitlines(), version)
    if notes is None:
        print(f"::error file={CHANGELOG}::no '## {version} (YYYY-MM-DD)' section")
        return 1
    if not notes:
        print(f"::error file={CHANGELOG}::the {version} section is empty")
        return 1
    output.write_text(notes + "\n", encoding="utf-8")
    print(f"Notes for {version}:\n{notes}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
