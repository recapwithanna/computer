#!/usr/bin/env python3
"""CITS study material -> colorful HTML -> PDF via Playwright."""
import re, html, os, sys
from pathlib import Path

BASE = Path("/home/user/cits_csa")
OUT = BASE / "pdf_output"
OUT.mkdir(exist_ok=True)

CSS = """
@page {
  size: A4;
  margin: 16mm 14mm 18mm 14mm;
  @bottom-center { content: counter(page) " / " counter(pages); font-size: 9px; color:#888; font-family:'Noto Sans Devanagari'; }
}
* { box-sizing: border-box; }
body {
  font-family: 'Noto Sans Devanagari', 'FreeSans', sans-serif;
  color: #2b2b3a; line-height: 1.65; font-size: 10.5pt; margin: 0;
}
h1,h2,h3,h4 { font-family:'Noto Sans Devanagari', sans-serif; line-height:1.35; }

/* Cover banner */
.banner {
  background: linear-gradient(135deg,#4f6ef7 0%,#7b5cf0 50%,#9b4de8 100%);
  color:#fff; border-radius:14px; padding:26px 30px; margin-bottom:22px;
  box-shadow:0 6px 18px rgba(79,110,247,.28); page-break-inside:avoid;
}
.banner .kicker { font-size:10px; letter-spacing:2px; text-transform:uppercase; opacity:.9; }
.banner h1 { margin:8px 0 6px 0; font-size:21pt; color:#fff; }
.banner .sub { font-size:11pt; opacity:.95; }
.banner .meta { margin-top:10px; font-size:9.5pt; opacity:.92; }

h2 {
  font-size:14.5pt; color:#fff; background:linear-gradient(90deg,#4f6ef7,#7b5cf0);
  border-radius:8px; padding:8px 14px; margin:22px 0 10px 0; page-break-after:avoid;
}
h2 .no { background:rgba(255,255,255,.22); border-radius:6px; padding:1px 9px; margin-right:8px; }
h3 { font-size:12pt; color:#4f46e5; margin:16px 0 6px 0; page-break-after:avoid;
     border-left:5px solid #7b5cf0; padding-left:10px; }
h4 { font-size:10.5pt; color:#6d28d9; margin:12px 0 4px 0; page-break-after:avoid; }
p { margin:6px 0; }
ul, ol { margin:6px 0 8px 0; padding-left:22px; }
li { margin:3px 0; }
strong { color:#4f46e5; }
b { color:#4f46e5; }
code {
  font-family:'DejaVu Sans Mono','FreeMono',monospace; font-size:9pt;
  background:#f1f0fe; color:#4338ca; padding:1px 5px; border-radius:4px;
}
pre {
  background:#1e1b33; color:#d7d4ff; border-radius:10px; padding:12px 16px;
  font-family:'DejaVu Sans Mono','FreeMono',monospace; font-size:8.8pt; line-height:1.55;
  overflow-wrap:break-word; white-space:pre-wrap; page-break-inside:avoid;
  border-left:5px solid #7b5cf0; margin:10px 0;
}
pre code { background:none; color:inherit; padding:0; }

/* Tables */
table { border-collapse:collapse; width:100%; margin:10px 0; font-size:9.6pt; page-break-inside:auto; }
th { background:linear-gradient(180deg,#5b7cfa,#7b5cf0); color:#fff; padding:7px 9px; text-align:left;
     border-radius:6px 6px 0 0; }
td { border:1px solid #d9d7f5; padding:6px 9px; vertical-align:top; }
tr:nth-child(even) td { background:#f5f4fe; }
tr { page-break-inside:avoid; }

/* Callouts */
.box { border-radius:10px; padding:11px 15px; margin:10px 0; page-break-inside:avoid; }
.tip   { background:#e7f7ee; border:1.5px solid #2fbf71; }
.tip   .t { color:#16794a; font-weight:700; }
.key   { background:#fff4e0; border:1.5px solid #f0a83c; }
.key   .t { color:#b96a00; font-weight:700; }
.warn  { background:#fdeaea; border:1.5px solid #e05a5a; }
.warn  .t { color:#c0392b; font-weight:700; }
.note  { background:#eef0fe; border:1.5px solid #6b7bf5; }
.note  .t { color:#4f46e5; font-weight:700; }
hr { border:none; border-top:2px dashed #d9d7f5; margin:18px 0; }
.small { font-size:9pt; color:#6b6b7d; }
.pagebreak { page-break-before: always; }
"""

def md_to_html(md: str) -> str:
    lines = md.split("\n")
    out, i = [], 0
    in_code = False
    def inline(t):
        t = html.escape(t)
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
        return t
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("```"):
            if not in_code:
                out.append("<pre>"); in_code = True
            else:
                out.append("</pre>"); in_code = False
            i += 1; continue
        if in_code:
            out.append(html.escape(line)); i += 1; continue
        # table
        if s.startswith("|") and s.endswith("|"):
            tbl = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip()); i += 1
            if len(tbl) >= 2:
                rows = []
                for r in tbl:
                    if re.match(r"^\|[\s:\-|]+\|$", r): continue
                    rows.append([c.strip() for c in r.strip("|").split("|")])
                if rows:
                    h = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
                    b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
                    out.append(f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>")
            continue
        if re.match(r"^#{1,4}\s", s):
            lv = len(re.match(r"^(#{1,4})\s", s).group(1))
            out.append(f"<h{lv}>{inline(s[lv+1:])}</h{lv}>"); i += 1; continue
        if s.startswith("- [ ] ") or s.startswith("- [x] "):
            out.append(f"<li>{inline(s[6:])}</li>"); i += 1; continue
        if s.startswith("- ") or s.startswith("* "):
            out.append(f"<li>{inline(s[2:])}</li>"); i += 1; continue
        if re.match(r"^\d+\.\s", s):
            out.append(f"<li>{inline(re.sub(r'^\\d+\\.\\s', '', s))}</li>"); i += 1; continue
        if s == "---":
            out.append("<hr>"); i += 1; continue
        if s == "":
            i += 1; continue
        out.append(f"<p>{inline(s)}</p>"); i += 1
    if in_code: out.append("</pre>")
    return "\n".join(out)

def wrap(title, subtitle, meta, body_html, accent="#4f6ef7"):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body>
<div class="banner" style="background:linear-gradient(135deg,{accent} 0%,#7b5cf0 55%,#9b4de8 100%)">
  <div class="kicker">CITS · Computer Software Applications</div>
  <h1>{html.escape(title)}</h1>
  <div class="sub">{html.escape(subtitle)}</div>
  <div class="meta">{html.escape(meta)}</div>
</div>
{body_html}
</body></html>"""

def to_pdf(name, title, subtitle, md_text, accent):
    html_doc = wrap(title, subtitle, "BharatSkills · हिंदी medium · NSQF Level-5", md_to_html(md_text), accent)
    hpath = OUT / f"{name}.html"
    hpath.write_text(html_doc, encoding="utf-8")
    pdf = OUT / f"{name}.pdf"
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page()
        page.goto(f"file://{hpath}")
        page.wait_for_timeout(600)
        page.pdf(path=str(pdf), format="A4", print_background=True,
                 margin={"top":"16mm","bottom":"18mm","left":"14mm","right":"14mm"})
        b.close()
    size = pdf.stat().st_size
    print(f"OK  {pdf.name}  ({size/1024:.0f} KB)")

# ---- document plan ----
T = BASE
jobs = []

# 1. Syllabus
jobs.append(("01_syllabus", "पूर्ण syllabus ·教学大纲", "CITS Computer Software Applications —课程的全部内容、模块、学习目标与考试结构",
             (T/"01_syllabus/01_syllabus_hindi.md").read_text(encoding="utf-8"), "#2f6bff"))

# 2. Notes (7)
accents = ["#2f6bff","#0e9f6e","#7c3aed","#d97706","#e11d48","#0891b2","#db2777"]
for idx, f in enumerate(sorted((T/"02_notes").glob("*.md"))):
    title = f.stem.replace("module","MODUL").replace("_"," ")
    jobs.append((f"notes_{f.stem}", f"学习笔记 · {title}",
                 "官方教材内容的详细印地语讲解 — 概念、例子、代码、必背要点",
                 f.read_text(encoding="utf-8"), accents[idx % len(accents)]))

# 3. Question practice — combine into 2 PDFs
def combine(files):
    return "\n\n<hr>\n\n".join(f"<div class='pagebreak'></div><h2>{f.stem.replace('module','MODUL').replace('_',' ').upper()}</h2>" + f.read_text(encoding="utf-8") for f in files)

qs = sorted((T/"03_question_practice").glob("*.md"))
jobs.append(("qb_part1_modules1-4", "题库练习（上）· 模块1–4", "选择题 + 理论题，附印地语答案与讲解",
             combine(qs[:4]), "#0e9f6e"))
jobs.append(("qb_part2_modules5-7", "题库练习（下）· 模块5–7", "选择题 + 理论题，附印地语答案与讲解",
             combine(qs[4:]), "#0e9f6e"))

# 4. Mock tests
for f in sorted((T/"04_mock_tests").glob("*.md")):
    jobs.append((f"mock_{f.stem}", f"模拟试卷 · {f.stem.replace('mock_','').replace('_',' ').upper()}",
                 "对标官方题库题型的完整模拟卷（附答案与评分参考）",
                 f.read_text(encoding="utf-8"), "#e11d48"))

# 5. Teaching methodology + lesson plan
tm = (T/"05_teaching_methodology/01_teaching_methodology_notes.md").read_text(encoding="utf-8")
lp = (T/"05_teaching_methodology/02_lesson_plan_template.md").read_text(encoding="utf-8")
jobs.append(("teaching_methodology", "教学法 + 教案模板", "讲师培训：教学方法、课堂管理、评估 + 可填写的教案模板",
             tm + "\n\n<hr>\n\n" + lp, "#7c3aed"))

# 6. Revision + glossary
rv = (T/"06_revision/01_revision_notes.md").read_text(encoding="utf-8")
gl = (T/"06_revision/02_glossary_hindi_english.md").read_text(encoding="utf-8")
jobs.append(("revision_glossary", "快速复习 + 术语表", "考前速记要点 + 印地语/英语/中文术语表",
             rv + "\n\n<hr>\n\n" + gl, "#0891b2"))

if __name__ == "__main__":
    for name, title, sub, md, acc in jobs:
        to_pdf(name, title, sub, md, acc)
    print("\nALL DONE ->", OUT)
