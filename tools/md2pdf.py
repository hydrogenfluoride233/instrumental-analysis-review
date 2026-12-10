"""md2pdf v2 sample renderer: new TOC style, chapter page-break + centered h2,
decorative rules removed. Same CLI as md2pdf.py: python md2pdf_v2.py in.md out.pdf
"""
import html, json, re, subprocess, sys, pathlib, tempfile, shutil, os, hashlib

KATEX = pathlib.Path(__file__).resolve().parent / "katex"

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
CSS = """
@page { size: A4; margin: 16mm 16mm 18mm 16mm; @bottom-center { content: counter(page); font-family: "Times New Roman", serif; font-size: 10pt; color: #444; } }
body { font-family: "Times New Roman", "SimSun", serif; font-size: 12pt; line-height: 1.55; color: #111; }
h1 { font-family: "Times New Roman", "SimHei", sans-serif; font-size: 17pt; text-align: center; margin: 0 0 6px; }
h2 { font-family: "Times New Roman", "SimHei", sans-serif; font-size: 15pt; margin: 20px 0 8px; break-after: avoid; page-break-after: avoid; }
h2.chap { text-align: center; page-break-before: always; margin: 0 0 14px; padding-top: 1mm; }
h3 { font-family: "Times New Roman", "SimHei", sans-serif; font-size: 13pt; margin: 14px 0 4px; break-after: avoid; page-break-after: avoid; }
h4 { font-family: "Times New Roman", "SimHei", sans-serif; font-size: 12pt; margin: 8px 0 3px; color: #111; break-after: avoid; page-break-after: avoid; }
p { margin: 4px 0; }
b, strong { color: #1a4f9e; font-family: "Times New Roman", "SimHei", sans-serif; font-weight: normal; }
ul { margin: 4px 0; padding-left: 26px; }
li { margin: 3px 0; }
.numitem { display: flex; margin: 3px 0; }
.numitem > .n { flex: 0 0 auto; min-width: 1em; }
.numitem > .tx { flex: 1 1 auto; }
.jj .numitem { margin: 1px 0; }
.mark { position: relative; padding-left: 11px; margin: 5px 0; }
.mark::before { content: ""; position: absolute; left: 0; top: 0.28em; width: 3px; height: 1.15em; background: #b3261e; }
table { border-collapse: collapse; width: auto; max-width: 100%; margin: 9px auto; font-size: 11.5pt; break-inside: avoid; page-break-inside: avoid; }
td:first-child, th:first-child { white-space: nowrap; }
p:has(+ table) { break-after: avoid; page-break-after: avoid; }
.numitem:has(+ table), .numitem:has(+ div table) { break-after: avoid; page-break-after: avoid; }
.numitem:has(+ .disp), .numitem:has(+ p .katex-display) { break-after: avoid; page-break-after: avoid; }
table { border-top: 1.5pt solid #000; border-bottom: 1.5pt solid #000; }
th, td { border: none; padding: 3px 8px; text-align: center; vertical-align: middle; }
th { border-bottom: 0.75pt solid #000; font-weight: normal; }
blockquote { border: none; background: none; padding: 0; margin: 5px 0 5px 2.2em; font-size: 10.5pt; color: #222; break-inside: avoid; page-break-inside: avoid; }
.aside { border-left: 2px solid #c9c9c9; padding: 1px 0 1px 10px; margin: 7px 0; font-size: 10.6pt; color: #555; }
.aside h4 { font-size: 11pt; color: #777; margin: 5px 0 2px; }
.aside table { font-size: 10.6pt; }
.aside b, .aside strong { color: #333; }
.jj { background: #f8f4ea; border-left: 3px solid #c8a45a; padding: 3px 10px 4px; margin: 8px 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; break-inside: auto; page-break-inside: auto; orphans: 2; widows: 2; }
.q { background: #edf3fa; border-left: 3px solid #8aa9cc; padding: 3px 10px 4px; margin: 6px 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; break-inside: avoid; page-break-inside: avoid; }
.q p { margin: 2px 0; }
.jj::before { content: "讲解"; display: block; font-family: SimHei, "黑体"; font-size: 9.5pt; color: #a07c30; margin-bottom: 1px; }
.jj.cont::before { content: none; }
.jj > :first-child { break-before: avoid; page-break-before: avoid; }
hr { border: none; height: 10px; margin: 0; }
.pg { color: #555; font-size: 11pt; }
.nowrap { white-space: nowrap; }
.katex { font-size: 1.05em; }
.disp { margin: 6px 0; text-align: center; }
.rr { color: #b3261e; font-family: "Times New Roman", "SimHei", sans-serif; }
.bb { color: #1a4f9e; }
.toc { background: #f7f7f7; border-left: 3px solid #3a3a3a; padding: 7px 15px 6px; margin: 10px 0 14px; font-size: 10.2pt; }
.toch { font-family: "Times New Roman", "SimHei", sans-serif; font-size: 10.2pt; color: #666; letter-spacing: 0.35em; margin-bottom: 3px; }
.toc .row { display: flex; align-items: baseline; line-height: 1.35; }
.toc .row.chap { font-family: "Times New Roman", "SimHei", sans-serif; font-size: 11.2pt; margin-top: 5px; }
.toc .row.sub .t { padding-left: 2em; }
.toc .dots { flex: 1 1 auto; border-bottom: 1px dotted #9a9a9a; margin: 0 6px 4px; min-width: 16px; }
.toc .pn { font-variant-numeric: tabular-nums; }
.toc .grp { break-inside: avoid; }
table.cardA { border: none; background: #faf9f6; border-left: 3px solid #3a3a3a; border-top: 1px solid #3a3a3a; margin: 5px 0 14px; font-size: 10.8pt; width: 100%; }
table.cardA th { display: none; }
table.cardA td { text-align: left; vertical-align: top; padding: 3px 10px; }
table.cardA td:first-child { font-family: "Times New Roman", "SimHei", sans-serif; white-space: nowrap; }
table.cardB { border: none; margin: 5px 0 14px; font-size: 10.8pt; width: 100%; }
table.cardB th { display: none; }
table.cardB td { text-align: left; vertical-align: top; padding: 4px 9px; }
table.cardB tr:nth-child(odd) { background: #f2f2f2; }
table.cardB td:first-child { font-family: "Times New Roman", "SimHei", sans-serif; white-space: nowrap; }
"""

def inline(s):
    s = html.escape(s)
    s = s.replace("\\*", "*")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"==(.+?)==", r'<span class="rr">\1</span>', s)
    s = re.sub(r"\+\+(.+?)\+\+", r'<span class="bb">\1</span>', s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    s = re.sub(r"（(p\d+[–\-~、p\d]*)）", r'<span class="pg">（\1）</span>', s)
    s = re.sub(r"p\d+(?:[–\-]\d+)?", lambda m: f"<span class='nowrap'>{m.group(0)}</span>", s)
    return s

def render_toc(rows):
    body, grp, open_grp = [], [], False
    for r in rows:
        if len(r) < 2:
            continue
        t, p = r[0], r[1]
        if not t or t == "标题" or set(t) <= set("-: "):
            continue
        if "答题记录" in t:
            continue
        cls = "sub"
        t = t.strip()
        if t.startswith("**") and t.endswith("**"):
            t = t[2:-2]
            cls = "chap"
        if cls == "chap":
            if grp:
                body.append("<div class='grp'>" + "".join(grp) + "</div>")
            grp, open_grp = [], True
        grp.append(
            f"<div class='row {cls}'><span class='t'>{inline(t)}</span>"
            f"<span class='dots'></span><span class='pn'>{inline(p)}</span></div>")
    if grp:
        body.append("<div class='grp'>" + "".join(grp) + "</div>")
    return "<div class='toc'><div class='toch'>目录</div>" + "".join(body) + "</div>"

def is_chapter(text):
    return bool(re.match(r"^第\s*\d+\s*章", text.strip()))

def convert(md):
    out, lines, i = [], md.split("\n"), 0
    pending = ""
    sub = 0
    inq = False
    qb = False
    jjs = False
    jjo = False

    def ensureq():
        nonlocal qb
        if inq and not qb:
            out.append("<div class='q'>"); qb = True

    def closeq():
        nonlocal qb
        if qb:
            out.append("</div>"); qb = False
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1; continue
        if l.strip() in ("<!-- cardA -->", "<!-- cardB -->"):
            pending = "cardA" if "cardA" in l else "cardB"; i += 1; continue
        m = re.match(r"<!-- include (.+?) -->", l.strip())
        if m:
            f = (BASE / m.group(1)).resolve()
            if f.exists():
                lines[i:i + 1] = f.read_text(encoding="utf-8").split("\n")
                continue
            i += 1; continue
        if l.strip() == "<!-- break -->":
            out.append("<div style='page-break-before:always'></div>"); i += 1; continue
        if l.strip() == "<!-- TOC -->":
            rows = []; i += 1
            while i < len(lines) and lines[i].strip() != "<!-- /TOC -->":
                if lines[i].startswith("|"):
                    rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            i += 1
            out.append(render_toc(rows)); continue
        if l.strip() == "<!-- 讲解 -->":
            closeq()
            out.append("<div class='jj'>"); jjs = True; jjo = True; sub = 0; i += 1; continue
        if l.strip() == "<!-- 练习 -->":
            closeq(); inq = True; sub = 0; i += 1; continue
        if l.strip() == "<!-- /练习 -->":
            closeq(); inq = False; i += 1; continue
        if l.strip() == "<!-- /讲解 -->":
            closeq()
            if jjo:
                out.append("</div>"); jjo = False
            jjs = False; i += 1; continue
        if l.strip() == "<!-- aside -->":
            out.append("<div class='aside'>"); i += 1; continue
        if l.strip() == "<!-- /aside -->":
            out.append("</div>"); i += 1; continue
        if l.strip().startswith("<!--") and l.strip().endswith("-->"):
            i += 1; continue
        m = re.match(r"(#{1,4}) (.*)", l)
        if m:
            closeq()
            sub = 0
            n, txt = len(m.group(1)), m.group(2)
            cls = " class='chap'" if n == 2 and is_chapter(txt) else ""
            out.append(f"<h{n}{cls}>{inline(txt)}</h{n}>"); last_text = txt; i += 1; continue
        m = re.match(r"!\[(.*?)\]\((.+?)\)(?:\{(\d+)%\})?\s*$", l.strip())
        if m:
            cap, path, w = m.group(1), m.group(2), m.group(3) or "60"
            p = pathlib.Path(path)
            if not p.is_absolute():
                p = (BASE / p).resolve()
            out.append(f"<figure style='margin:5px 0;text-align:center'><img src='{p.as_uri()}' style='max-width:{w}%;max-height:7.0cm;vertical-align:middle'>"
                       + (f"<figcaption style='font-size:9.5pt;color:#555'>{inline(cap)}</figcaption>" if cap else "")
                       + "</figure>")
            i += 1; continue
        if l.strip() == "---":
            if inq:
                closeq(); i += 1; continue
            if qb:
                closeq()
                k = i + 1
                while k < len(lines) and not lines[k].strip():
                    k += 1
                nxt = lines[k].strip() if k < len(lines) else ""
                if jjs and not nxt.startswith("**练 ") and nxt != "<!-- /讲解 -->":
                    out.append("<div class='jj cont'>"); jjo = True
                i += 1; continue
            out.append("<hr>"); i += 1; continue
        if l.strip().startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            cls = pending or ("cardA" if "本章考点卡" in last_text else "")
            h = f"<table{(' class=' + chr(39) + cls + chr(39)) if cls else ''}><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr>"
            for r in rows[2:]:
                h += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
            ensureq()
            style = f" style='margin-left:{sub}em;margin-right:auto'" if sub else ""
            out.append(f"<div{style}>" + h + "</table></div>"); pending = ""; continue
        if l.strip().startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:]); i += 1
            ensureq()
            style = f" style='margin-left:{sub}em'" if sub else ""
            if sub and items and all(x.startswith("**") for x in items):
                for x in items:
                    out.append(f"<div class='mark'{style}>{inline(x)}</div>")
            else:
                out.append(f"<ul{style}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        m = re.match(r"^(\d+)\.\s+(.*)$", l)
        if m:
            ensureq()
            out.append(f"<div class='numitem' style='margin-left:1em'><span class='n'>{m.group(1)}.&nbsp;</span><span class='tx'>{inline(m.group(2))}</span></div>")
            sub = 2; i += 1; continue
        m = re.match(r"^(（\d+）)\s*(.*)$", l)
        if m:
            ensureq()
            out.append(f"<div class='numitem' style='margin-left:2em'><span class='n'>{m.group(1)}&nbsp;</span><span class='tx'>{inline(m.group(2))}</span></div>")
            sub = 5; i += 1; continue
        m = re.match(r"^([①-⑳])\s*(.*)$", l)
        if m:
            ensureq()
            out.append(f"<div class='numitem' style='margin-left:5em'><span class='n'>{m.group(1)}&nbsp;</span><span class='tx'>{inline(m.group(2))}</span></div>")
            sub = 6; i += 1; continue
        if l.startswith("> "):
            buf = []
            while i < len(lines) and lines[i].startswith("> "):
                buf.append(inline(lines[i][2:])); i += 1
            ensureq()
            out.append("<blockquote>" + "<br>".join(buf) + "</blockquote>"); continue
        if l.startswith("**练 ") and not inq:
            closeq()
            if jjo:
                out.append("</div>"); jjo = False
            out.append("<div class='q'>"); qb = True
        ensureq()
        style = f" style='margin-left:{sub}em'" if sub else ""
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"(#|\||- |> |---|<!|\d+\.\s|（\d+）|[①-⑳])", lines[i].strip()):
            buf.append(inline(lines[i].strip())); i += 1
        out.append(f"<p{style}>" + "<br>".join(buf) + "</p>")
        last_text = buf[-1] if buf else last_text
    return "\n".join(out)

MATH_RE = re.compile(r"\$\$(.+?)\$\$|\$(.+?)\$", re.S)

def pull_math(md):
    items = []
    def rep(m):
        disp = m.group(1) is not None
        items.append({"tex": (m.group(1) if disp else m.group(2)).strip(), "display": disp})
        return f"@@M{len(items)-1}@@"
    return MATH_RE.sub(rep, md), items

def render_math(items):
    if not items:
        return []
    r = subprocess.run(["node", str(KATEX / "render.js")], input=json.dumps(items), capture_output=True,
                       text=True, encoding="utf-8", cwd=str(KATEX), check=True)
    return json.loads(r.stdout)

QUICK = "--quick" in sys.argv        # 速查版：讲解、练习两块一起去掉
FORMAL = QUICK or "--formal" in sys.argv          # 旧开关，只删讲解
NOQUESTIONS = QUICK or "--noquestions" in sys.argv  # 旧开关，只删练习
args = [x for x in sys.argv[1:] if x not in ("--quick", "--formal", "--noquestions")]
src, dst = pathlib.Path(args[0]), pathlib.Path(args[1])
BASE = src.resolve().parent
md = src.read_text(encoding="utf-8")

def _include(m):
    for base in (BASE, BASE.parent, BASE.parent.parent):
        f = (base / m.group(1)).resolve()
        if f.exists():
            return f.read_text(encoding="utf-8")
    return ""

md = re.sub(r"^<!-- include (.+?) -->\s*$", _include, md, flags=re.M)
if FORMAL:
    md = re.sub(r"^<!-- 讲解 -->[ 	]*\n.*?^<!-- /讲解 -->[ 	]*\n?", "", md, flags=re.M | re.S)
if NOQUESTIONS:
    md = re.sub(r"^<!-- 练习 -->[ 	]*\n.*?^<!-- /练习 -->[ 	]*\n?", "", md, flags=re.M | re.S)
md, items = pull_math(md)
rendered = render_math(items)
body = convert(md)
body = re.sub(r"<p>@@M(\d+)@@</p>", lambda m: f"<div class='disp'>{rendered[int(m.group(1))]}</div>", body)
body = re.sub(r"@@M(\d+)@@", lambda m: rendered[int(m.group(1))], body)
for i, it in enumerate(items):
    if "公式错误" in rendered[i]:
        print("MATH ERROR:", it["tex"], file=sys.stderr)
doc = f"<!doctype html><html><head><meta charset='utf-8'><link rel='stylesheet' href='{(KATEX / 'node_modules/katex/dist/katex.min.css').as_uri()}'><style>{CSS}</style></head><body>{body}</body></html>"
tmp = pathlib.Path(tempfile.gettempdir()) / "pdfrender" / (hashlib.md5(str(src.resolve()).encode()).hexdigest()[:12] + "-v2.html")
tmp.parent.mkdir(parents=True, exist_ok=True)
tmp.write_text(doc, encoding="utf-8")
dst.parent.mkdir(parents=True, exist_ok=True)
dst.unlink(missing_ok=True)
prof = pathlib.Path(tempfile.mkdtemp(prefix="edge-pdf-"))
try:
    # Edge 的 headless 对含空格/中文的用户目录不写文件，静默返回 0；换短 ASCII 目录
    prof_arg = f"{os.environ.get('SystemDrive', 'C:')}/edgeprof-{os.getpid()}"
except Exception:
    prof_arg = str(prof)
try:
    subprocess.run([EDGE, "--headless=old", "--disable-gpu", "--no-pdf-header-footer",
                    f"--user-data-dir={prof_arg}",
                    f"--print-to-pdf={dst.as_posix()}", tmp.resolve().as_uri()], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
finally:
    shutil.rmtree(prof, ignore_errors=True)
    shutil.rmtree(prof_arg, ignore_errors=True)
import time
for _ in range(120):
    if dst.exists() and dst.stat().st_size > 0:
        break
    time.sleep(0.5)
if not dst.exists():
    sys.exit(f"Edge 没有写出 PDF：{dst}")
print(dst, dst.stat().st_size)
