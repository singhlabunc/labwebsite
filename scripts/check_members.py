"""Check every _members/*.md file: required fields, allowed group, photo present and small enough.
Run: python3 scripts/check_members.py   (CI runs it on every pull request)"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GROUPS = {"PhD students", "Research staff", "Post-baccalaureate researchers", "Undergraduate researchers"}
REQUIRED = ["name", "group", "program", "joined", "photo"]
MAX_KB = 300
errors = []

for f in sorted((ROOT / "_members").glob("*.md")):
    if f.name == "TEMPLATE.md":
        continue
    rel = f.relative_to(ROOT)
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)+\.md", f.name):
        errors.append(f"{rel}: name the file firstname-lastname.md (lowercase, hyphens)")
    text = f.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        errors.append(f"{rel}: must start with a --- front matter block --- (copy _members/TEMPLATE.md)")
        continue
    meta = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"([a-z_]+):\s*(.*?)\s*(#.*)?$", line)
        if kv:
            meta[kv.group(1)] = kv.group(2).strip("\"'")
    for k in REQUIRED:
        if not meta.get(k):
            errors.append(f"{rel}: missing '{k}'")
    if meta.get("published") == "false":
        errors.append(f"{rel}: delete the 'published: false' line or you won't show up")
    if meta.get("group") and meta["group"] not in GROUPS:
        errors.append(f"{rel}: group must be one of {sorted(GROUPS)}")
    if "example.com" in m.group(1) or "XXXXXXXX" in m.group(1) or "your-github-username" in m.group(1):
        errors.append(f"{rel}: replace or delete the template's example links")
    if not m.group(2).strip() or "One to three sentences" in m.group(2):
        errors.append(f"{rel}: write a short bio below the front matter")
    photo = meta.get("photo")
    if photo:
        p = ROOT / photo
        if not photo.startswith("assets/people/"):
            errors.append(f"{rel}: put your photo in assets/people/")
        elif not p.exists():
            errors.append(f"{rel}: photo {photo} not found (check spelling and capitalization)")
        elif p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
            errors.append(f"{rel}: photo should be .jpg, .png or .webp")
        elif p.stat().st_size > MAX_KB * 1024:
            errors.append(f"{rel}: photo is {p.stat().st_size // 1024} KB; shrink it under {MAX_KB} KB")

if errors:
    print("Problems found:\n  - " + "\n  - ".join(errors))
    sys.exit(1)
print("All member files look good.")
