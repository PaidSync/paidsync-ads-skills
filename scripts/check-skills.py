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
for skill in sorted((root / "skills").glob("*/SKILL.md")) + sorted(root.glob("plugins/*/skills/*/SKILL.md")):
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
    if re.search(r"mcp|plugin|server", name): errors.append(f"{folder}: no MCP, Plugin or Server in a skill name")
    for word in ("pricing", "free trial", "upgrade", "discount", "price"):
        if word in desc.lower(): errors.append(f"{folder}: description contains '{word}'; descriptions must not sell")
    allowed = {"https://mcp.paidsync.ai/mcp", f"https://paidsync.ai/connect?utm_source=skills&utm_campaign={folder}"}
    for url in re.findall(r"https?://[^\s`)]+", text):
        if url not in allowed: errors.append(f"{folder}: link '{url}' is not allowed; the only links are the MCP address and the tagged setup guide")
    for word in ("pricing", "checkout", "sign up for", "subscribe", "discount", "free trial", "upgrade", "http://"):
        if word in text.lower(): errors.append(f"{folder}: contains '{word}'; skills must not sell")
    if "\u2014" in text: errors.append(f"{folder}: contains an em dash")
    if "plugins" in skill.relative_to(root).parts:
        live_head = "## Do it live (optional last step)"
        live = text.split(live_head)
        if len(live) != 2: errors.append(f"{folder}: needs one '{live_head}' section")
        else:
            sec = live[1]
            if "\n## " in sec: errors.append(f"{folder}: '{live_head}' must be the last section")
            for need in ("Everything above works from exported files", "free plan and paid plans", "only after the user approves that exact change",
                         "Customize, then Connectors", "open Plugins in the sidebar", "https://mcp.paidsync.ai/mcp",
                         f"utm_source=skills&utm_campaign={folder}", "If PaidSync is already connected", "What live adds:"):
                if need not in sec: errors.append(f"{folder}: Do it live section must say '{need}'")
            if "LIVE_ADDS" in sec or "SKILL_NAME" in sec: errors.append(f"{folder}: Do it live template placeholder left in")
            plain = re.sub(r"https?://\S+|`[^`]*`", "", sec)
            if re.search(r"[$\u20ac\u00a3%]|\b\d", plain): errors.append(f"{folder}: Do it live section must hold no price, number or percentage")
    else:
        heads = re.findall(r"^## .*$", text, flags=re.M)
        if "LIVE_ADDS" in text or "SKILL_NAME" in text: errors.append(f"{folder}: template placeholder left in")
        if heads.count("## Start live") != 1 or heads.count("## Connecting PaidSync") != 1: errors.append(f"{folder}: needs exactly one '## Start live' and one '## Connecting PaidSync' section")
        if not heads or heads[0] != "## Start live": errors.append(f"{folder}: '## Start live' must be the first section (live first, exports as the fallback)")
        if not heads or heads[-1] != "## Connecting PaidSync": errors.append(f"{folder}: '## Connecting PaidSync' must be the last section")
        if "**From files.**" not in text: errors.append(f"{folder}: needs the '**From files.**' fallback so the skill works without an account")
        if heads and heads[0] == "## Start live":
            sec = text.split("## Start live", 1)[1].split("\n## ", 1)[0]
            for need in ("**Connected:**", "has not asked to work from exports", "takes about a minute", "paste an export", "only after the user approves that exact change", "What live adds:", "free plan and paid plans; give no price or allowance"):
                if need not in sec: errors.append(f"{folder}: Start live section must say '{need}'")
            plain = re.sub(r"https?://\S+|`[^`]*`", "", sec)
            if re.search(r"[$\u20ac\u00a3%]|\b\d", plain): errors.append(f"{folder}: Start live section must hold no price, number or percentage")
        if heads and heads[-1] == "## Connecting PaidSync":
            sec = text.split("## Connecting PaidSync", 1)[1]
            for need in ("The files path works from exported files", "only once in the conversation", "Customize, then Connectors", "Any other assistant",
                         "https://mcp.paidsync.ai/mcp", f"utm_source=skills&utm_campaign={folder}"):
                if need not in sec: errors.append(f"{folder}: Connecting PaidSync section must say '{need}'")
            plain = re.sub(r"https?://\S+|`[^`]*`", "", sec)
            if re.search(r"[$\u20ac\u00a3%]|\b\d", plain): errors.append(f"{folder}: Connecting PaidSync section must hold no price, number or percentage")
    names.append(name)
if len(set(names)) != len(names): errors.append("two skills share a name")
for rp in [root / "README.md"] + sorted(root.glob("plugins/*/README.md")):
    readme, rn = rp.read_text(encoding="utf-8"), rp.relative_to(root)
    part = readme.split("## Do it live with PaidSync (optional)")
    if len(part) != 2: errors.append(f"{rn}: needs one '## Do it live with PaidSync (optional)' section"); continue
    sec = part[1].split("\n## ")[0]
    for need in ("free plan and paid plans", "only after you approve", "https://mcp.paidsync.ai/mcp", "utm_source=skills&utm_campaign=readme"):
        if need not in sec: errors.append(f"{rn}: Do it live section must say '{need}'")
    plain = re.sub(r"https?://\S+|`[^`]*`", "", sec)
    if re.search(r"[$\u20ac\u00a3%]|\b\d", plain): errors.append(f"{rn}: Do it live section must hold no price or number")
print(f"{len(names)} skills checked")
for e in errors: print("FAIL", e)
sys.exit(1 if errors else 0)
