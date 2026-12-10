#!/usr/bin/env python3
"""Check the files this repository publishes.

Every layout under layout/ must parse as JSON. Every .foxe must be a readable zip
holding package.json and dist/extension.js, and must carry no source code: no
TypeScript or JSX file, no src/ folder, no source map file, and no source map
inlined in or referenced from its JavaScript.

Run from anywhere: python3 .github/scripts/check-artifacts.py [ROOT]
ROOT defaults to the repository root. Exits 1 on any problem, printing one GitHub
annotation per problem.
"""

import hashlib
import json
import pathlib
import re
import sys
import zipfile

# Published before this check existed: a development build whose extension.js
# inlines its sources in source maps, kept by decision. The checksum pins the
# exception to that exact file, so a replacement under the same name is checked
# in full.
KNOWN_SOURCE_BUILDS = {
    "extension/automatepro-io-control-panel/"
    "lemvosgmbh.automatepro-io-control-panel-1.0.1.foxe":
        "cd5e7d7957ace8dc66f062950c432063c4d745a66d126e2d83c4b4e777cf6233",
}

REQUIRED_ENTRIES = ("package.json", "dist/extension.js")
SOURCE_SUFFIXES = (".ts", ".tsx", ".jsx", ".map")
# A base64 payload after the data URI; a bundler's runtime can contain the bare
# prefix as a string without carrying any map.
INLINE_MAP = re.compile(rb"sourceMappingURL=data:application/json[^,\s]*,[A-Za-z0-9+/=]{40}")
MAP_REFERENCE = re.compile(rb"sourceMappingURL=[^\s'\"]+\.map")


def foxe_problems(path, relative):
    """Return the problems of one .foxe archive."""
    try:
        archive = zipfile.ZipFile(path)
    except zipfile.BadZipFile:
        return ["is not a zip archive"]
    with archive:
        if archive.testzip() is not None:
            return ["has a corrupt entry"]
        names = archive.namelist()
        problems = [f"lacks {entry}" for entry in REQUIRED_ENTRIES if entry not in names]
        for name in names:
            if name.startswith("src/") or name.endswith(SOURCE_SUFFIXES):
                problems.append(f"carries source file {name}")
        if "package.json" in names:
            try:
                package = json.loads(archive.read("package.json"))
            except ValueError:
                problems.append("has a package.json that is not JSON")
            else:
                for key in ("name", "version"):
                    if not isinstance(package.get(key), str):
                        problems.append(f"has no {key} in package.json")
        known = KNOWN_SOURCE_BUILDS.get(relative)
        if known is not None:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if digest == known:
                return problems
            problems.append("differs from the known build of that name and is checked in full")
        for name in names:
            if not name.endswith(".js"):
                continue
            data = archive.read(name)
            if b"sourcesContent" in data or INLINE_MAP.search(data):
                problems.append(f"inlines a source map in {name}")
            if MAP_REFERENCE.search(data):
                problems.append(f"references a source map file from {name}")
    return problems


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else __file__).resolve()
    if len(sys.argv) <= 1:
        root = root.parents[2]
    failed = False
    for path in sorted(root.glob("layout/*.json")):
        relative = path.relative_to(root).as_posix()
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            print(f"::error file={relative}::not valid JSON: {error}")
            failed = True
        else:
            print(f"OK {relative}")
    for path in sorted(root.rglob("*.foxe")):
        relative = path.relative_to(root).as_posix()
        if relative.startswith(".git/"):
            continue
        problems = foxe_problems(path, relative)
        for problem in problems:
            print(f"::error file={relative}::{problem}")
        failed = failed or bool(problems)
        if not problems:
            note = " (known source build, exempt)" if relative in KNOWN_SOURCE_BUILDS else ""
            print(f"OK {relative}{note}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
