"""Structural catalog of tb80r_polished.txt.

Does not modify the extract and does not copy handler bodies.
Writes reader-catalog.md, reader-properties.tsv, and reader-dll.tsv.

    python3 docs/openscript/catalog.py
"""
import hashlib
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "archive/trail/tbwp0003/tb80r_polished.txt"
OUT = Path(__file__).resolve().parent
lines = SRC.read_text(errors="replace").splitlines()

def is_named_decl(s):
    return re.match(r"(?i)^to (handle|get|set)\s+\S+", s) is not None

bodies = []
i = 0
n = len(lines)
while i < n:
    raw = lines[i]
    s = raw.strip()
    if raw[:1] in (" ", "\t") or not s or s.startswith("--"):
        i += 1
        continue
    if is_named_decl(s):
        j = i + 1
        while j < n:
            r2 = lines[j]
            s2 = r2.strip()
            if r2[:1] not in (" ", "\t") and s2 and not s2.startswith("--"):
                if s2.lower() == "end" or is_named_decl(s2) or re.match(r"(?i)^to (handle|get|set)\s*$", s2):
                    break
            j += 1
        end = j if j < n and lines[j].strip().lower() == "end" else j - 1
        bodies.append((i + 1, end + 1, s))
        i = j + 1 if j < n and lines[j].strip().lower() == "end" else j
        continue
    i += 1

def statements(a, b):
    out = []
    for k in range(a - 1, b):
        t = lines[k].strip()
        if t and not t.startswith("--") and t.lower() != "end":
            out.append(t)
    return out

def classify(stmt):
    body = stmt[1:]
    if not body:
        return "empty", ""
    if len(body) == 1 and re.match(r"(?i)^forward(\s+to\s+system)?\s*$", body[0]):
        return "forward", body[0]
    joined = "\n".join(body)
    has_ctrl = any(re.match(r"(?i)^(if|step|while|conditions|linkdll)\b", x) for x in body)
    pages = re.findall(r'of page "([^"]+)"', joined, re.I)
    if pages and not has_ctrl and len(body) <= 4:
        return "page-call", pages[0]
    if len(body) == 1:
        m = re.match(r"(?i)^return\s+(.+?)\s+of\s+target\s*$", body[0])
        if m:
            return "get-prop", m.group(1)
        m = re.match(r"(?i)^(\S+)\s+of\s+target\s*=\s*value\s*$", body[0])
        if m:
            return "set-prop", m.group(1)
        m = re.match(r"(?i)^return\s+(.+)$", body[0])
        if m:
            return "return-one", m.group(1)[:80]
    return "logic", ""

def facts(stmt):
    text = "\n".join(stmt)
    controls = []
    for word in ("if", "else", "step", "while", "conditions", "when", "forward", "linkdll", "send", "get", "system", "local"):
        if re.search(rf"(?i)(?<![A-Za-z_]){word}(?![A-Za-z_])", text):
            controls.append(word)
    if re.search(r"(?i)sysLevel", text):
        controls.append("sysLevel")
    pages = []
    for p in re.findall(r'of page "([^"]+)"', text, re.I):
        if p not in pages:
            pages.append(p)
    sends = []
    for m in re.finditer(r"(?i)\bsend\s+(\S+)", text):
        name = m.group(1).rstrip(",")
        if name not in sends:
            sends.append(name)
    dlls = []
    for m in re.finditer(r'(?i)\blinkdll(?:32)?\s+"([^"]+)"', text):
        if m.group(1) not in dlls:
            dlls.append(m.group(1))
    for m in re.finditer(r"(?i)\blinkdll(?:32)?\s+([A-Za-z_][\w]*)", text):
        if m.group(1).lower() not in ("linkdll", "linkdll32") and m.group(1) not in dlls:
            dlls.append(m.group(1))
    return controls, pages, sends[:8], dlls[:6]

variants = {}
for a, b, header in bodies:
    m = re.match(r"(?i)^(to handle|to get|to set)\s+(\S+)", header)
    kind, name = m.group(1).lower(), m.group(2)
    stmt = statements(a, b)
    shape, detail = classify(stmt)
    controls, pages, sends, dlls = facts(stmt)
    nstmt = max(0, len(stmt) - 1)
    norm = "\n".join(re.sub(r"\s+", " ", x) for x in stmt[1:])
    digest = hashlib.sha1(norm.encode()).hexdigest()[:10]
    info = variants.setdefault((name, digest), {
        "a": a, "b": b, "kind": kind, "shape": shape, "detail": detail,
        "nstmt": nstmt, "controls": controls, "pages": pages,
        "sends": sends, "dlls": dlls, "copies": 0, "name": name,
    })
    info["copies"] += 1

def one_line(info):
    span = f"L{info['a']}–{info['b']}"
    base = (
        f"`{info['name']}` — {info['kind']}, {span}, "
        f"{info['copies']} identical cop(y/ies), {info['nstmt']} statements"
    )
    if info["shape"] == "empty":
        return base + ". Empty body."
    if info["shape"] == "forward":
        return base + f". Only `{info['detail']}`."
    if info["shape"] == "page-call":
        return base + f". Returns or sends on to page \"{info['detail']}\" of this book."
    if info["shape"] == "get-prop":
        return base + f". Returns `{info['detail']} of target`."
    if info["shape"] == "set-prop":
        return base + f". Sets `{info['detail']} of target`."
    if info["shape"] == "return-one":
        return base + f". Single return: `{info['detail']}`."
    bits = []
    if info["controls"]:
        bits.append("uses " + ", ".join(info["controls"]))
    if info["pages"]:
        bits.append("pages " + ", ".join(f'"{p}"' for p in info["pages"][:4]))
    if info["sends"]:
        bits.append("sends " + ", ".join(info["sends"][:6]))
    if info["dlls"]:
        bits.append("linkdll " + ", ".join(info["dlls"]))
    extra = ". " + "; ".join(bits) + "." if bits else ". No if, send, page call, or linkdll in this body."
    return base + extra

groups = defaultdict(list)
for info in variants.values():
    if info["shape"] == "page-call":
        key = ("page-call", info["detail"])
    elif info["shape"] == "logic":
        key = ("logic", info["pages"][0] if info["pages"] else "(no page call)")
    else:
        key = (info["shape"], "")
    groups[key].append(info)

names = {info["name"] for info in variants.values()}
order = ["empty", "forward", "get-prop", "set-prop", "return-one", "page-call", "logic"]
out = []
out.append("# Reader handler catalog")
out.append("")
out.append("Generated by `python3 docs/openscript/catalog.py` from `archive/trail/tbwp0003/tb80r_polished.txt`.")
out.append("Identical copies of a body are one line. A different body of the same name is a separate line.")
out.append("A line states which controls, pages, sends, and libraries that body contains. It is not a transcript.")
out.append("")
out.append(f"Declarations parsed: {len(bodies)}. Unique names: {len(names)}. Distinct bodies: {len(variants)}.")
shape_counts = Counter(v["shape"] for v in variants.values())
out.append("Distinct bodies by shape: " + ", ".join(f"{k} {shape_counts[k]}" for k in order if shape_counts[k]) + ".")
out.append("")

def emit(title, items):
    out.append(f"## {title}")
    out.append("")
    for info in sorted(items, key=lambda s: (s["name"].lower(), s["a"])):
        out.append("- " + one_line(info))
    out.append("")

emit("Empty bodies", [i for i in variants.values() if i["shape"] == "empty"])
emit("Forward only", [i for i in variants.values() if i["shape"] == "forward"])
emit("Return one property of target", [i for i in variants.values() if i["shape"] == "get-prop"])
emit("Set one property of target", [i for i in variants.values() if i["shape"] == "set-prop"])
emit("Single return", [i for i in variants.values() if i["shape"] == "return-one"])

out.append("## Page calls with no branch")
out.append("")
out.append("The body is only a return or a send onto another page of this system book.")
out.append("")
pages = sorted({k[1] for k in groups if k[0] == "page-call"}, key=str.lower)
for page in pages:
    items = groups[("page-call", page)]
    out.append(f"### {page}")
    out.append("")
    for info in sorted(items, key=lambda s: (s["name"].lower(), s["a"])):
        out.append("- " + one_line(info))
    out.append("")

out.append("## Bodies with logic")
out.append("")
out.append("Grouped by the first page name the body calls, or by no page call.")
out.append("")
logic_pages = sorted({k[1] for k in groups if k[0] == "logic"}, key=lambda s: (s.startswith("("), s.lower()))
for page in logic_pages:
    items = groups[("logic", page)]
    out.append(f"### {page}")
    out.append("")
    for info in sorted(items, key=lambda s: (s["name"].lower(), s["a"])):
        out.append("- " + one_line(info))
    out.append("")

(OUT / "reader-catalog.md").write_text("\n".join(out))

# properties: ident of target/self/mainWindow
prop = Counter()
prop_re = re.compile(r"\b([A-Za-z_][\w]*)\s+of\s+(target|self|mainWindow|this book)\b", re.I)
for line in lines:
    if line.strip().startswith("--"):
        continue
    for m in prop_re.finditer(line):
        prop[(m.group(1), m.group(2))] += 1
with (OUT / "reader-properties.tsv").open("w") as f:
    f.write("property\tobject\tlines\n")
    for (prop_name, obj), n in prop.most_common():
        f.write(f"{prop_name}\t{obj}\t{n}\n")

dll = Counter()
in_dll = False
current = None
for line in lines:
    s = line.strip()
    if s.startswith("--"):
        continue
    m = re.match(r'(?i)^linkdll(?:32)?\s+"([^"]+)"', s)
    m2 = re.match(r"(?i)^linkdll(?:32)?\s+(\S+)", s)
    if m or m2:
        current = m.group(1) if m else m2.group(1).strip('"')
        in_dll = True
        continue
    if in_dll:
        if s.lower() in ("end", "end if"):
            in_dll = False
            current = None
            continue
        fm = re.search(r"\b([A-Za-z_][\w]*)\s*\(", s)
        if fm and current and fm.group(1).lower() not in ("string", "word", "int", "long", "dword", "void"):
            dll[(current, fm.group(1))] += 1

with (OUT / "reader-dll.tsv").open("w") as f:
    f.write("library\tfunction\tdeclarations\n")
    for (lib, fn), n in sorted(dll.items(), key=lambda kv: (kv[0][0].lower(), kv[0][1].lower())):
        f.write(f"{lib}\t{fn}\t{n}\n")

print(f"bodies {len(bodies)} distinct {len(variants)} catalog lines {len(out)}")
print("shapes", Counter(v["shape"] for v in variants.values()))
print(f"properties {len(prop)} dll rows {len(dll)}")
