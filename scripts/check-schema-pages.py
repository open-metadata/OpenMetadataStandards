#!/usr/bin/env python3
"""Compare the JSON Schema blocks embedded in docs/ pages with the schemas in schemas/.

A page embeds a schema in a ```json block that contains
"$id": "https://open-metadata.org/schema/<path>". Blocks may be abridged, but they must not
contradict the source schema. For each block this script reports:

  dialect     the block's $schema differs from the source schema's $schema
  stale       a property or definition that the source schema does not have
  missing     a top-level property, or a definition, of the source schema that the block omits
  enum        an enum whose values differ from the source schema at the same path
  enum-doc    an enum value of the block that the page text outside JSON blocks does not name as `value`
  parse       the block is not valid JSON

Usage: scripts/check-schema-pages.py [page.md ...]   (default: every page under docs/)
Exit status is 1 when any finding is reported.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ID_PREFIX = "https://open-metadata.org/schema/"
FENCE = re.compile(r"^(?P<indent>[ \t]*)```json[^\n]*\n(?P<body>.*?)^(?P=indent)```", re.S | re.M)


def blocks(text):
    for m in FENCE.finditer(text):
        indent = len(m.group("indent"))
        body = "\n".join(line[indent:] for line in m.group("body").splitlines())
        if f'"$id": "{ID_PREFIX}' in body:
            yield text[: m.start()].count("\n") + 1, body


def resolve(schema, fragment):
    node = schema
    for part in fragment.strip("/").split("/"):
        if part:
            node = node[part]
    return node


def enums(node, path=""):
    """Yield (path, values) for every enum, with a path built from property and definition names."""
    if isinstance(node, dict):
        if isinstance(node.get("enum"), list):
            yield path or "/", node["enum"]
        for key, value in node.items():
            if key in ("properties", "definitions", "$defs") and isinstance(value, dict):
                for name, child in value.items():
                    yield from enums(child, f"{path}/{name}")
            elif key in ("items", "additionalProperties", "not") and isinstance(value, dict):
                yield from enums(value, path + "[]" if key == "items" else path)
            elif key in ("oneOf", "anyOf", "allOf") and isinstance(value, list):
                for child in value:
                    yield from enums(child, path)


def check(page):
    findings = []
    text = page.read_text()
    prose = FENCE.sub("", text)
    for line, body in blocks(text):
        try:
            block = json.loads(body)
        except json.JSONDecodeError as err:
            findings.append((line, "parse", str(err)))
            continue
        schema_id = block.get("$id", "")
        rel, _, fragment = schema_id[len(ID_PREFIX):].partition("#")
        source_file = ROOT / "schemas" / rel
        if not source_file.exists():
            findings.append((line, "stale", f"schema file {rel} does not exist"))
            continue
        source_root = json.loads(source_file.read_text())
        try:
            source = resolve(source_root, fragment)
        except (KeyError, TypeError):
            findings.append((line, "stale", f"{schema_id} does not resolve"))
            continue
        where = rel + (f"#{fragment}" if fragment else "")
        if "$schema" in block and block["$schema"] != source_root.get("$schema"):
            findings.append((line, "dialect", f"{where}: {block['$schema']} != {source_root.get('$schema')}"))
        for key in ("properties", "definitions"):
            have = set(block.get(key, {}))
            want = set(source.get(key, {}))
            for name in sorted(have - want):
                findings.append((line, "stale", f"{where}: {key}.{name}"))
            for name in sorted(want - have):
                findings.append((line, "missing", f"{where}: {key}.{name}"))
        source_enums = dict(enums(source))
        for path, values in enums(block):
            expected = source_enums.get(path)
            if expected is not None and values != expected:
                added = [v for v in expected if v not in values]
                removed = [v for v in values if v not in expected]
                detail = f"missing {added}" if added else ""
                detail += (" " if detail else "") + (f"extra {removed}" if removed else "")
                findings.append((line, "enum", f"{where}: {path} {detail or 'order differs'}"))
            undocumented = [v for v in (expected or values) if f"`{v}`" not in prose]
            if undocumented:
                findings.append((line, "enum-doc", f"{where}: {path} {undocumented}"))
    return findings


def main(argv):
    pages = [pathlib.Path(p) for p in argv] or sorted((ROOT / "docs").rglob("*.md"))
    total = 0
    for page in pages:
        for line, kind, detail in check(page):
            total += 1
            print(f"{page.relative_to(ROOT) if page.is_absolute() else page}:{line}: {kind}: {detail}")
    print(f"{total} finding(s)", file=sys.stderr)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
