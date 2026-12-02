"""Inventory archive/trail/tbwp0003/tb80r_polished.txt.

Writes handlers.tsv, pages.tsv, and sections.tsv next to this file.
Does not modify the extract.

    python3 docs/openscript/inventory.py
"""
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "archive/trail/tbwp0003/tb80r_polished.txt"
OUT = Path(__file__).resolve().parent

decls = []
pages = Counter()
banners = Counter()
with SRC.open(errors="replace") as f:
    for i, line in enumerate(f, 1):
        s = line.strip()
        m = re.match(r"^(to handle|to get|to set)\s+(\S+)", s, re.I)
        if m and not s.startswith("--"):
            decls.append((m.group(2), m.group(1).lower(), i))
        if not s.startswith("--"):
            for pm in re.finditer(r'of page "([^"]+)"', line, re.I):
                pages[pm.group(1)] += 1
        bm = re.match(r"--\*{4,}\s*(.+?)\s*$", s)
        if bm:
            title = bm.group(1).strip(" *")
            if title and set(title) - {"*", " "}:
                banners[title] += 1

uniq = {}
for name, kind, i in decls:
    u = uniq.setdefault(name, {"n": 0, "first": i, "kinds": Counter()})
    u["n"] += 1
    u["kinds"][kind] += 1

def kinds(u):
    return "+".join(
        f"{k}:{u['kinds'][k]}" for k in ("to handle", "to get", "to set") if u["kinds"][k]
    )

rows = sorted(uniq.items(), key=lambda kv: (-kv[1]["n"], kv[0].lower()))
with (OUT / "handlers.tsv").open("w") as out:
    out.write("name\tdecl_count\tkinds\tfirst_line\n")
    for name, u in rows:
        out.write(f"{name}\t{u['n']}\t{kinds(u)}\t{u['first']}\n")

with (OUT / "pages.tsv").open("w") as out:
    out.write("page\tof_page_references\n")
    for name, n in pages.most_common():
        out.write(f"{name}\t{n}\n")

with (OUT / "sections.tsv").open("w") as out:
    out.write("banner\toccurrences\n")
    for name, n in banners.most_common():
        out.write(f"{name}\t{n}\n")

print(f"lines scanned from {SRC.name}")
print(f"declarations {len(decls)} unique {len(uniq)} pages {len(pages)} banners {len(banners)}")
