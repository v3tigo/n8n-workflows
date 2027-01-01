"""Validate every workflow JSON in this repo: structure, connections, no secrets.

Covers the template library in workflows/ plus the numbered workflows at the
repo root (00/07/09/12). Credential references are allowed only when the id is
a REPLACE_WITH_... placeholder; anything else looks like a real credential id
that should never be committed.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECRET_PATTERNS = [r"sk-[A-Za-z0-9]{20,}", r"ghp_[A-Za-z0-9]{20,}", r"AKIA[0-9A-Z]{16}",
                   r"-----BEGIN", r"Bearer [A-Za-z0-9._-]{20,}"]
ALLOWED_TYPE_PREFIXES = ("n8n-nodes-base.", "@n8n/n8n-nodes-langchain.")
TRIGGER_HINTS = ("trigger", "webhook")


def is_trigger(node: dict) -> bool:
    node_type = node.get("type", "").lower()
    return any(hint in node_type for hint in TRIGGER_HINTS)


def validate(path: Path) -> list[str]:
    errors = []
    try:
        wf = json.loads(path.read_text())
    except json.JSONDecodeError as e:
        return [f"{path.name}: invalid JSON: {e}"]
    nodes = wf.get("nodes") or []
    if not wf.get("name"):
        errors.append(f"{path.name}: missing workflow name")
    if len(nodes) < 3:
        errors.append(f"{path.name}: fewer than 3 nodes")
    names = [n.get("name") for n in nodes]
    if len(names) != len(set(names)):
        errors.append(f"{path.name}: duplicate node names")
    for n in nodes:
        if not n.get("type", "").startswith(ALLOWED_TYPE_PREFIXES):
            errors.append(f"{path.name}: node {n.get('name')} has unexpected type {n.get('type')}")
        for cred_type, cred in (n.get("credentials") or {}).items():
            cred_id = str((cred or {}).get("id", ""))
            if not cred_id.startswith("REPLACE_WITH_"):
                errors.append(
                    f"{path.name}: node {n.get('name')} embeds a non-placeholder "
                    f"{cred_type} credential id; use REPLACE_WITH_... placeholders"
                )
    for src, conn in (wf.get("connections") or {}).items():
        if src not in names:
            errors.append(f"{path.name}: connection from unknown node {src}")
        for branch in conn.get("main", []):
            for target in branch:
                if target.get("node") not in names:
                    errors.append(f"{path.name}: connection to unknown node {target.get('node')}")
    text = path.read_text()
    for pat in SECRET_PATTERNS:
        if re.search(pat, text):
            errors.append(f"{path.name}: possible secret matching {pat}")
    # every non-trigger node should be reachable from some connection
    targeted = {t["node"] for c in (wf.get("connections") or {}).values()
                for b in c.get("main", []) for t in b}
    for n in nodes:
        if not is_trigger(n) and n.get("name") not in targeted:
            errors.append(f"{path.name}: node {n.get('name')} is not connected")
    return errors


def workflow_files(root: Path = ROOT) -> list[Path]:
    templates = sorted((root / "workflows").glob("*.json"))
    numbered = sorted(p for p in root.glob("[0-9]*.json"))
    return templates + numbered


def main() -> int:
    files = workflow_files()
    if not files:
        print("no workflows found"); return 1
    all_errors = []
    for f in files:
        errs = validate(f)
        print(f"{'OK ' if not errs else 'FAIL'} {f.relative_to(ROOT)}")
        all_errors += errs
    for e in all_errors:
        print(" ", e)
    print(f"{len(files)} workflows, {len(all_errors)} errors")
    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main())
