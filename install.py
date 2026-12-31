"""Install project-local UI guidance. No network or global configuration."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument("--target", required=True, type=Path)
parser.add_argument("--tool", choices=["codex", "claude", "both", "generic"], default="both")
parser.add_argument("--check", action="store_true", help="Preview without writing")
parser.add_argument("--instructions", action="store_true", help="Connect project instruction files")
parser.add_argument("--update-known", action="store_true", help="Replace exact stock files from known releases")
parser.add_argument("--with-guide", action="store_true", help="Also copy the optional human learning workbook")
args = parser.parse_args()
src = Path(__file__).resolve().parent
root = args.target.resolve(strict=True)
if not root.is_dir() or root == src:
    parser.error("Select a separate project directory")
if args.tool == "generic" and args.instructions:
    parser.error("Generic mode uses docs/ux-playbook/skills directly. Omit --instructions.")
dirs = {"codex": ".agents/skills", "claude": ".claude/skills", "generic": "docs/ux-playbook/skills"}
selected = ["codex", "claude"] if args.tool == "both" else [args.tool]
previous = json.loads((src / "previous.json").read_text(encoding="utf-8")) if args.update_known else {}
changes = []


def conflict(path):
    parser.error("Conflict, nothing planned for overwrite: " + str(path))


def inspect(path):
    for parent in path.parents:
        if parent == root:
            break
        if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
            conflict(parent)
    if path.is_symlink() or (path.exists() and not path.is_file()):
        conflict(path)
    return path.read_bytes() if path.exists() else None


def plan(source, target):
    # Check every component even for a listed path under a linked directory.
    current = src
    for part in source.relative_to(src).parts:
        current /= part
        if current.is_symlink():
            conflict(current)
    if not source.is_file():
        conflict(source)
    before = inspect(target)
    after = source.read_bytes()
    if before == after:
        return
    if before is not None:
        expected = previous.get(source.relative_to(src).as_posix(), [])
        if hashlib.sha256(before).hexdigest() not in expected:
            conflict(target)
    changes.append((target, before, after))


# Explicit distribution list. Never discover project files by walking the source.
resources = ["PROMPTS.md", "data/terms.json", "examples/Comparison.jsx",
             "examples/compare.md", "examples/compare.py"]
skills = [
    "dashboard-design/SKILL.md", "design-qa/SKILL.md", "design-review/SKILL.md",
    "mobile-ui-design/SKILL.md", "web-ui-design/SKILL.md", "ux-writing/SKILL.md",
    "ux-playbook/SKILL.md", "ux-playbook/decisions.md", "ux-playbook/field-tests.md",
    "ux-playbook/principles.md", "ux-playbook/references.md", "ux-playbook/screen-checks.md",
    "ux-playbook/assets/README.md", "ux-playbook/assets/chart.png",
    "ux-playbook/assets/error.png", "ux-playbook/assets/mobile.png", "ux-playbook/assets/web.png",
]
if args.with_guide:
    resources.append("guide.html")
for name in resources:
    plan(src / name, root / "docs/ux-playbook" / name)
for tool in selected:
    for name in skills:
        plan(src / "skills" / name, root / dirs[tool] / name)

start = "<!-- ux-playbook:begin -->"
end = "<!-- ux-playbook:end -->"


migrations = set()


def describe(path, tool, data):
    text = data.decode("utf-8")
    pos = text.index(start)
    first = text.count("\n", 0, pos) + 1
    last = text.count("\n", 0, text.index(end, pos)) + 1
    print(f"BLOCK {path} lines {first}-{last}, {len(data)} bytes, {dirs[tool]}/ux-playbook")
    if tool == "codex" and len(data) >= 32768:
        print("WARNING: file alone reaches Codex default combined 32 KiB budget. Check session loading.")
    if tool == "claude" and len(text.splitlines()) >= 200:
        print("WARNING: Claude Code recommends under 200 lines. This is not a hard limit.")


def connect(path, tool, prefix=""):
    before = inspect(path)
    try:
        body = (before or b"").decode("utf-8")
    except UnicodeDecodeError:
        conflict(path)
    if "\0" in body:
        conflict(path)
    label = "Codex" if tool == "codex" else "Claude Code"
    template = (src / "instructions.md").read_text(encoding="utf-8").strip()
    block = template.replace("{skills}", dirs[tool]).replace("{tool}", label)
    newline = "\r\n" if "\r\n" in body else "\n"
    if "ux-playbook:begin" in body or "ux-playbook:end" in body:
        if body.count(start) != 1 or body.count(end) != 1 or body.index(end) < body.index(start):
            conflict(path)
        i, j = body.index(start), body.index(end) + len(end)
        if (i and body[i-1] != "\n") or (body[j:] and not body[j:].startswith(("\n", "\r\n"))):
            conflict(path)
        current = body[i:j].replace("\r\n", "\n")
        if current == block:
            describe(path, tool, before)
            return
        known = previous.get("instructions.md#" + tool, [])
        if hashlib.sha256(current.encode("utf-8")).hexdigest() not in known:
            parser.error(f"{path}: compare marked block with instructions.md. Only stock blocks can use --update-known.")
        after = (body[:i] + block.replace("\n", newline) + body[j:]).encode("utf-8")
        migrations.add(path)
    else:
        spacing = "" if not body else ("\n" if body.endswith("\n") else "\n\n")
        tail = (spacing + prefix + block + "\n").replace("\n", newline).encode("utf-8")
        after = (before or b"") + tail
    describe(path, tool, after)
    changes.append((path, before, after))


if args.instructions:
    agents = root / "AGENTS.md"
    if "codex" in selected:
        override = root / "AGENTS.override.md"
        active = override if (inspect(override) or b"").strip() else agents
        connect(active, "codex")
        print("Codex", active)
    if "claude" in selected:
        primary, alt = root / "CLAUDE.md", root / ".claude/CLAUDE.md"
        path = alt if inspect(primary) is None and inspect(alt) is not None else primary
        # Preserve the existing AGENTS fallback when introducing a new CLAUDE.md.
        prefix = ""
        existing = (inspect(agents) or b"").strip() if inspect(path) is None else b""
        # A generated Codex-only file has no user rules to import.
        if existing.startswith(start.encode()) and existing.count(start.encode()) == 1 and existing.endswith(end.encode()):
            generated = (src / "instructions.md").read_text(encoding="utf-8").strip()
            generated = generated.replace("{skills}", dirs["codex"]).replace("{tool}", "Codex")
            if existing.replace(b"\r\n", b"\n") == generated.encode():
                existing = b""
        if existing:
            prefix = "@AGENTS.md\n\n"
        connect(path, "claude", prefix)
        print("Claude", path)
        if prefix:
            print("Import existing AGENTS.md in new CLAUDE.md")

for path, before, after in changes:
    action = "ADD" if before is None else "UPDATE"
    if path in migrations:
        action = "MIGRATE"
    elif before is not None and path.name in {"CLAUDE.md", "AGENTS.md", "AGENTS.override.md"}:
        if not after.startswith(before):
            raise RuntimeError("Existing instruction text must be preserved")
        action = "APPEND"
    print("PLAN" if args.check else "WRITE", action, path)
    if args.check:
        continue
    path.parent.mkdir(parents=True, exist_ok=True)
    if inspect(path) != before:
        raise RuntimeError("File changed during installation: " + str(path))
    if before is None:
        with path.open("xb") as out:
            out.write(after)
    else:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
            tmp = Path(out.name)
            out.write(after)
        try:
            tmp.chmod(path.stat().st_mode & 0o777)
            os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)
if args.check:
    print("Selected files only. Project rule conflicts and AI session loading require separate review.")
print("Pending" if args.check else "Added", len(changes))
