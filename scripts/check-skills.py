#!/usr/bin/env python3
"""Checks every skill folder before a pull request. Reads files only; makes no network calls."""
import pathlib, re, sys
try:
    import yaml
except ImportError:
    sys.exit("needs PyYAML: pip install pyyaml")

root = pathlib.Path(__file__).resolve().parent.parent
errors = []
names = []
for skill in sorted((root / "skills").glob("*/SKILL.md")):
    text = skill.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) < 3 or parts[0].strip():
        errors.append(f"{skill}: frontmatter must open the file"); continue
    meta = yaml.safe_load(parts[1])
    name, desc = meta.get("name", ""), meta.get("description", "")
    folder = skill.parent.name
    if name != folder: errors.append(f"{folder}: name '{name}' must match the folder")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64: errors.append(f"{folder}: name must be lowercase words joined by hyphens, 64 characters at most")
    if not desc or len(desc) > 500: errors.append(f"{folder}: description must exist and stay under 500 characters ({len(desc)})")
    if "<" in desc or ">" in desc: errors.append(f"{folder}: no angle brackets in the description")
    if len(text) > 12000: errors.append(f"{folder}: SKILL.md is over 12,000 characters; move detail to a reference file")
    for word in ("pricing", "checkout", "sign up for", "subscribe", "discount", "free trial", "http://", "https://"):
        if word in text.lower(): errors.append(f"{folder}: contains '{word}'; skills must not link out or sell")
    if "—" in text: errors.append(f"{folder}: contains an em dash")
    live = text.split("## Connecting live accounts (optional)")
    if len(live) != 2: errors.append(f"{folder}: needs one '## Connecting live accounts (optional)' section")
    else:
        sec = live[1]
        for need in ("free plan and paid plans", "only after they approve", "connector directory", "ChatGPT's apps", "If PaidSync is already connected"):
            if need not in sec: errors.append(f"{folder}: live accounts section must say '{need}'")
        if re.search(r"[$€£]|\b\d", sec): errors.append(f"{folder}: live accounts section must hold no price or number")
    names.append(name)
if len(set(names)) != len(names): errors.append("two skills share a name")
readme = (root / "README.md").read_text(encoding="utf-8")
part = readme.split("## Live accounts with PaidSync (optional)")
if len(part) != 2: errors.append("README: needs one '## Live accounts with PaidSync (optional)' section")
else:
    sec = part[1].split("\n## ")[0]
    for need in ("free plan and paid plans", "only after you approve", "connector directory", "ChatGPT's apps"):
        if need not in sec: errors.append(f"README: PaidSync section must say '{need}'")
    if re.search(r"[$€£]|\b\d|https?://", sec): errors.append("README: PaidSync section must hold no price, number or link")
print(f"{len(names)} skills checked")
for e in errors: print("FAIL", e)
sys.exit(1 if errors else 0)
