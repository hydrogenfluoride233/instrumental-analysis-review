"""Build a table of contents with page numbers for a summary md.

Usage: python toc.py <in.md> <out.pdf>

The md must contain the markers:
    <!-- TOC -->
    <!-- /TOC -->
Everything between them is replaced by a 标题/页 table built from the
"## " and "### " headings.

Page numbers come from a throwaway pass: a copy of the md (same folder,
so images still resolve) gets a unique ASCII token prefixed to every
heading; after rendering, each token's page is read back with pdftotext.
"""
import re, subprocess, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
MD2PDF = HERE / "md2pdf.py"
START, END = "<!-- TOC -->", "<!-- /TOC -->"


def pdf_pages(pdf):
    r = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", str(pdf), "-"],
                       capture_output=True, text=True, encoding="utf-8", check=True)
    return [p for p in r.stdout.split("\f") if p.strip() or True]


def build(headings, pagemap):
    rows = ["| 标题 | 页 |", "|---|---|"]
    for i, (lvl, text) in enumerate(headings):
        page = pagemap.get(i, "")
        name = ("　" + text) if lvl == "###" else ("**" + text + "**")
        rows.append(f"| {name} | {page} |")
    return "\n".join(rows) + "\n"


def set_toc(md_path, body):
    s = md_path.read_text(encoding="utf-8")
    i, j = s.index(START), s.index(END)
    new = s[:i + len(START)] + "\n\n" + body + "\n" + s[j:]
    md_path.write_text(new, encoding="utf-8", newline="")


def render(md_path, pdf):
    subprocess.run([sys.executable, str(MD2PDF), str(md_path), str(pdf)] + FLAGS,
                   check=True, stdout=subprocess.DEVNULL)


FLAGS = [x for x in sys.argv[1:] if x in ("--quick", "--formal", "--noquestions")]
sys.argv = [sys.argv[0]] + [x for x in sys.argv[1:] if x not in ("--quick", "--formal", "--noquestions")]


def main():
    md = pathlib.Path(sys.argv[1]).resolve()
    pdf = pathlib.Path(sys.argv[2])
    src = md.read_text(encoding="utf-8")
    i, j = src.index(START), src.index(END)
    outside = src[:i] + src[j:]
    heads = [(m.group(1), m.group(2).strip())
             for m in re.finditer(r"^(##|###) (.+)$", outside, re.M)]

    # pass 1: temp copy with tokens on every heading
    tok = [f"ZZH{n:03d}ZZ" for n in range(len(heads))]
    lines, k = [], 0
    for ln in src.split("\n"):
        m = re.match(r"^(##|###) (.+)$", ln)
        if m and k < len(heads):
            ln = f"{m.group(1)} {m.group(2)} {tok[k]}"
            k += 1
        lines.append(ln)
    tmp_md = md.parent / "_toc_pass1.md"
    tmp_pdf = md.parent / "_toc_pass1.pdf"
    tmp_md.write_text("\n".join(lines), encoding="utf-8", newline="")
    try:
        render(tmp_md, tmp_pdf)
        flat = ["".join(p.split()) for p in pdf_pages(tmp_pdf)]
        pagemap = {}
        for n, t in enumerate(tok):
            for pid, text in enumerate(flat):
                if t in text:
                    pagemap[n] = str(pid + 1)
                    break
    finally:
        tmp_md.unlink(missing_ok=True)
        tmp_pdf.unlink(missing_ok=True)

    set_toc(md, build(heads, pagemap))
    render(md, pdf)
    print(md, len(heads), "headings, pages", len(flat), "missing",
          [i for i in range(len(heads)) if str(i) not in pagemap and i not in pagemap])


if __name__ == "__main__":
    main()
