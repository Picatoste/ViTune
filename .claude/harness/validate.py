"""Validate the SDD harness state: feature list, specs and base files.

Usage:
  python .claude/harness/validate.py          print a report, exit 1 on errors
  python .claude/harness/validate.py --hook   Claude Code hook mode, exit 2 on errors
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE_FILES = (
    "AGENTS.md", "CLAUDE.md", "CHECKPOINTS.md", "feature_list.json", "progress/current.md",
    "progress/history.md", "docs/architecture.md", "docs/conventions.md", "docs/specs.md",
    "docs/verification.md",
)
SPEC_FILES = ("requirements.md", "design.md", "tasks.md")
STATUSES = {"draft", "pending", "spec_ready", "in_progress", "in_review", "done", "blocked"}
NEEDS_SPEC = {"spec_ready", "in_progress", "in_review", "done"}
ACTIVE = {"in_progress", "in_review"}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def check_spec(root: Path, name: str, status: str) -> list[str]:
    spec = root / "specs" / name
    missing = [f for f in SPEC_FILES if not read(spec / f).strip()]
    if missing:
        return [f"{name}: missing or empty in specs/{name}/: {', '.join(missing)}"]

    errors = []
    requirements = set(re.findall(r"^## (R\d+)\b", read(spec / "requirements.md"), re.M))
    tasks = read(spec / "tasks.md")
    covered = set(re.findall(r"\bR\d+\b", tasks))
    if not requirements:
        errors.append(f"{name}: requirements.md has no '## R<n>' headings")
    if requirements - covered:
        errors.append(f"{name}: no task covers {', '.join(sorted(requirements - covered))}")
    if covered - requirements:
        errors.append(f"{name}: tasks.md cites unknown {', '.join(sorted(covered - requirements))}")

    if status == "done":
        if re.search(r"^\s*- \[ \]", tasks, re.M):
            errors.append(f"{name}: done with unchecked tasks")
        implementation = set(re.findall(r"\bR\d+\b", read(root / f"progress/impl_{name}.md")))
        if requirements - implementation:
            untraced = ", ".join(sorted(requirements - implementation))
            errors.append(f"{name}: progress/impl_{name}.md does not trace {untraced}")
        if "**Veredicto:** APPROVED" not in read(root / f"progress/review_{name}.md"):
            errors.append(f"{name}: done without an APPROVED review")
    return errors


def validate(root: Path = ROOT) -> list[str]:
    errors = [f"missing base file: {f}" for f in BASE_FILES if not (root / f).is_file()]
    try:
        features = json.loads(read(root / "feature_list.json"))["features"]
        entries = [(f["id"], f["name"], f["kind"], f["status"], f["acceptance"]) for f in features]
    except (ValueError, KeyError, TypeError) as error:
        return errors + [f"feature_list.json is invalid: {error!r}"]

    for index, label in ((0, "id"), (1, "name")):
        if len({entry[index] for entry in entries}) != len(entries):
            errors.append(f"feature_list.json has a duplicated {label}")

    active = [name for _, name, _, status, _ in entries if status in ACTIVE]
    if len(active) > 1:
        errors.append(f"only one feature can be active, found: {', '.join(active)}")

    for _, name, kind, status, acceptance in entries:
        if not re.fullmatch(r"[a-z0-9_]+", str(name)):
            errors.append(f"{name}: name must be snake_case")
            continue
        if status not in STATUSES:
            errors.append(f"{name}: unknown status '{status}'")
        if kind not in {"feature", "research"}:
            errors.append(f"{name}: unknown kind '{kind}'")
        if status not in {"draft", "blocked"} and not acceptance:
            errors.append(f"{name}: '{status}' needs acceptance criteria")
        if kind == "feature" and status in NEEDS_SPEC:
            errors += check_spec(root, name, status)
        if kind == "research" and status == "done":
            if not read(root / f"progress/research_{name}.md").strip():
                errors.append(f"{name}: done without progress/research_{name}.md")
    return errors


def main() -> int:
    hook = "--hook" in sys.argv
    if hook:
        try:
            # A blocked stop must not block again, or the session would never end.
            if json.load(sys.stdin).get("stop_hook_active"):
                return 0
        except ValueError:
            pass

    errors = validate()
    for error in errors:
        print(f"[FAIL] {error}", file=sys.stderr if hook else sys.stdout)
    if not errors and not hook:
        print("[OK] harness state is valid")
    return (2 if hook else 1) if errors else 0


if __name__ == "__main__":
    sys.exit(main())
