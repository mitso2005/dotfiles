"""Generate the Codex and Claude Code agent files from the shared role sources.

Each agents/roles/<name>.md has simple `key: value` frontmatter and the role's
instructions as its body. `codex_*` keys go to the Codex TOML and `claude_*`
keys go to the Claude Code frontmatter with the prefix removed.

Usage: python3 agents/roles/build.py [--check]
"""

import json
from pathlib import Path
import sys

ROLES = Path(__file__).resolve().parent
REPO = ROLES.parents[1]
CODEX_DIR = REPO / "config/codex/agents"
CLAUDE_DIR = REPO / "config/claude/agents"
HEADER = "Generated from agents/roles/{name}.md by agents/roles/build.py. Edit the source, not this file."
CODEX_KEYS = {"codex_model": "model", "codex_effort": "model_reasoning_effort"}


def parse(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing frontmatter")
    head, body = text[4:].split("\n---\n", 1)
    meta = {}
    for line in head.splitlines():
        key, sep, value = line.partition(":")
        if not sep or not value.strip():
            raise ValueError(f"{path}: expected 'key: value', got {line!r}")
        meta[key.strip()] = value.strip()
    for key in ("name", "description"):
        if key not in meta:
            raise ValueError(f"{path}: missing {key}")
    if meta["name"] != path.stem:
        raise ValueError(f"{path}: name must match the file name")
    unknown = {k for k in meta if k not in ("name", "description", *CODEX_KEYS) and not k.startswith("claude_")}
    if unknown:
        raise ValueError(f"{path}: unknown keys {sorted(unknown)}")
    return meta, body.strip()


def toml_string(value):
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def codex(meta, body):
    if '"""' in body or "\\" in body:
        raise ValueError(f"{meta['name']}: body cannot contain triple quotes or backslashes")
    lines = [f"# {HEADER.format(**meta)}", f"name = {toml_string(meta['name'])}",
             f"description = {toml_string(meta['description'])}"]
    lines += [f"{CODEX_KEYS[k]} = {toml_string(v)}" for k, v in meta.items() if k in CODEX_KEYS]
    lines.append(f'developer_instructions = """\n{body}\n"""')
    return "\n".join(lines) + "\n"


def claude(meta, body):
    # JSON strings are valid YAML, so a colon in the description stays safe.
    lines = ["---", f"name: {meta['name']}", f"description: {json.dumps(meta['description'])}"]
    lines += [f"{k.removeprefix('claude_')}: {v}" for k, v in meta.items() if k.startswith("claude_")]
    lines += ["---", "", f"<!-- {HEADER.format(**meta)} -->", "", body]
    return "\n".join(lines) + "\n"


def main(check):
    outputs = {}
    for source in sorted(ROLES.glob("*.md")):
        meta, body = parse(source)
        outputs[CODEX_DIR / f"{source.stem}.toml"] = codex(meta, body)
        outputs[CLAUDE_DIR / f"{source.stem}.md"] = claude(meta, body)
    generated = {p for d, ext in ((CODEX_DIR, "toml"), (CLAUDE_DIR, "md")) for p in d.glob(f"*.{ext}")}
    stale = sorted(generated - outputs.keys())
    changed = sorted(p for p, text in outputs.items() if not p.exists() or p.read_text(encoding="utf-8") != text)

    if check:
        for path in [*changed, *stale]:
            print(f"Out of date: {path.relative_to(REPO)}. Run python3 agents/roles/build.py", file=sys.stderr)
        return 1 if changed or stale else 0
    for directory in (CODEX_DIR, CLAUDE_DIR):
        directory.mkdir(parents=True, exist_ok=True)
    for path in changed:
        path.write_text(outputs[path], encoding="utf-8")
    for path in stale:
        path.unlink()
    for path in [*changed, *stale]:
        print(f"{'Removed' if path in stale else 'Wrote'} {path.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"]):
        sys.exit(__doc__.strip().splitlines()[-1])
    try:
        sys.exit(main(sys.argv[1:] == ["--check"]))
    except ValueError as error:
        sys.exit(str(error))
