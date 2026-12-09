#!/usr/bin/env python3
"""Generate a complete colorful multi-page website from the CITS Hindi study material."""
import re, html
from pathlib import Path

BASE = Path("/home/user/cits_csa")
WEB = BASE / "website"
WEB.mkdir(exist_ok=True)

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
:root{
  --primary:#4f6ef7;--primary2:#7b5cf0;--accent:#9b4de8;
  --ink:#23212f;--muted:#6b6b80;--bg:#f6f6fe;--card:#ffffff;
  --green:#0e9f6e;--orange:#d97706;--red:#e11d48;--teal:#0891b2;--pink:#db2777;
}
body{font-family:'Noto Sans Devanagari','FreeSans',system-ui,sans-serif;color:var(--ink);
  background:var(--bg);line-height:1.7;font-size:16px}
a{color:var(--primary);text-decoration:none}
a:hover{text-decoration:underline}

/* Nav */
nav{position:sticky;top:0;z-index:50;background:linear-gradient(90deg,#4f6ef7,#7b5cf0,#9b4de8);
  box-shadow:0 4px 14px rgba(79,110,247,.3)}
nav .wrap{max-width:1100px;margin:0 auto;display:flex;align-items:center;gap:6px;padding:10px 18px;flex-wrap:wrap}
nav .brand{color:#fff;font-weight:800;font-size:17px;white-space:nowrap;margin-right:12px}
nav a.link{color:#fff;padding:7px 13px;border-radius:999px;font-size:14.5px;font-weight:600;transition:.2s}
nav a.link:hover{background:rgba(255,255,255,.22);text-decoration:none}
nav a.link.active{background:rgba(255,255,255,.95);color:var(--primary)}

.wrap{max-width:1100px;margin:0 auto;padding:0 18px}

/* Hero */
.hero{background:linear-gradient(135deg,#4f6ef7 0%,#7b5cf0 55%,#9b4de8 100%);color:#fff;
  padding:64px 24px 72px;text-align:center;border-radius:0 0 26px 26px}
.hero h1{font-size:34px;margin-bottom:14px;line-height:1.3}
.hero p{font-size:18px;opacity:.95;max-width:760px;margin:0 auto 22px}
.hero .badges{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:8px}
.hero .badge{background:rgba(255,255,255,.18);border:1px solid rgba(255,255,255,.3);
  padding:7px 16px;border-radius:999px;font-size:14px;font-weight:600}

/* Sections & headings */
.section{padding:42px 0}
h2.page-title{font-size:27px;color:var(--primary);margin-bottom:6px}
.page-sub{color:var(--muted);margin-bottom:26px;font-size:15.5px}
h2{font-size:21px;color:#fff;background:linear-gradient(90deg,var(--primary),var(--primary2));
  border-radius:10px;padding:11px 18px;margin:34px 0 14px;page-break-after:avoid}
h3{font-size:18px;color:var(--primary2);margin:24px 0 8px;border-left:5px solid var(--primary2);padding-left:12px}
h4{font-size:16px;color:var(--accent);margin:18px 0 6px}
p{margin:10px 0}
ul,ol{margin:10px 0 14px 24px}
li{margin:5px 0}
strong,b{color:var(--primary)}

code{font-family:'DejaVu Sans Mono',monospace;font-size:14px;background:#eef0fe;color:#4338ca;
  padding:2px 7px;border-radius:5px}
pre{background:#1e1b33;color:#d7d4ff;border-radius:12px;padding:16px 20px;
  font-family:'DejaVu Sans Mono',monospace;font-size:13.5px;line-height:1.6;
  overflow-x:auto;border-left:5px solid var(--primary2);margin:14px 0}
pre code{background:none;color:inherit;padding:0}

table{border-collapse:collapse;width:100%;margin:16px 0;font-size:14.5px;background:#fff;border-radius:10px;overflow:hidden}
th{background:linear-gradient(180deg,#5b7cfa,#7b5cf0);color:#fff;padding:10px 13px;text-align:left}
td{border:1px solid #e3e1f7;padding:9px 13px;vertical-align:top}
tr:nth-child(even) td{background:#f7f6fe}

.box{border-radius:12px;padding:14px 18px;margin:14px 0}
.tip{background:#e7f7ee;border:1.5px solid #2fbf71}.tip .t{color:#16794a;font-weight:700}
.key{background:#fff4e0;border:1.5px solid #f0a83c}.key .t{color:#b96a00;font-weight:700}
.warn{background:#fdeaea;border:1.5px solid #e05a5a}.warn .t{color:#c0392b;font-weight:700}
.note{background:#eef0fe;border:1.5px solid #6b7bf5}.note .t{color:#4f46e5;font-weight:700}
hr{border:none;border-top:2px dashed #d9d7f5;margin:26px 0}

/* Cards grid (home) */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:20px;margin-top:28px}
.card{background:var(--card);border-radius:16px;padding:24px;box-shadow:0 6px 18px rgba(79,110,247,.1);
  border-top:5px solid var(--primary);transition:.2s}
.card:hover{transform:translateY(-5px);box-shadow:0 12px 26px rgba(79,110,247,.2)}
.card .ic{font-size:30px;margin-bottom:10px}
.card h3{border:none;padding:0;margin:0 0 8px;color:var(--ink)}
.card p{color:var(--muted);font-size:14.5px;margin:0 0 14px}
.card .go{display:inline-block;font-weight:700;color:var(--primary)}
.c-blue{border-top-color:#2f6bff}.c-green{border-top-color:#0e9f6e}.c-purple{border-top-color:#7c3aed}
.c-orange{border-top-color:#d97706}.c-red{border-top-color:#e11d48}.c-teal{border-top-color:#0891b2}.c-pink{border-top-color:#db2777}

/* Module list (home) */
.mod-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;margin-top:24px}
.mod{background:#fff;border-radius:14px;padding:18px 20px;border-left:6px solid var(--primary);box-shadow:0 4px 12px rgba(0,0,0,.05)}
.mod .n{font-size:13px;font-weight:700;color:#fff;background:var(--primary);border-radius:6px;padding:2px 10px;display:inline-block;margin-bottom:8px}
.mod h4{margin:0 0 4px;color:var(--ink);font-size:16px}
.mod p{margin:0;color:var(--muted);font-size:14px}

/* Footer */
footer{background:#1e1b33;color:#c9c6e8;padding:34px 24px;margin-top:50px;text-align:center;font-size:14.5px}
footer b{color:#fff}

@media(max-width:640px){.hero h1{font-size:26px}.hero p{font-size:15px}nav .brand{display:none}}
"""

def md_to_html(md):
    lines = md.split("\n"); out=[]; i=0; in_code=False
    def inline(t):
        t=html.escape(t)
        t=re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t=re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
        return t
    while i<len(lines):
        s=lines[i].strip()
        if s.startswith("```"):
            if not in_code: out.append("<pre>"); in_code=True
            else: out.append("</pre>"); in_code=False
            i+=1; continue
        if in_code: out.append(html.escape(lines[i])); i+=1; continue
        if s.startswith("|") and s.endswith("|"):
            tbl=[]
            while i<len(lines) and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip()); i+=1
            if len(tbl)>=2:
                rows=[]
                for r in tbl:
                    if re.match(r"^\|[\s:\-|]+\|$", r): continue
                    rows.append([c.strip() for c in r.strip("|").split("|")])
                if rows:
                    h="".join(f"<th>{inline(c)}</th>" for c in rows[0])
                    b="".join("<tr>"+"".join(f"<td>{inline(c)}</td>" for c in r)+"</tr>" for r in rows[1:])
                    out.append(f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>")
            continue
        if re.match(r"^#{1,4}\s", s):
            lv=len(re.match(r"^(#{1,4})\s", s).group(1))
            out.append(f"<h{lv}>{inline(s[lv+1:])}</h{lv}>"); i+=1; continue
        if s.startswith("- [ ] ") or s.startswith("- [x] "):
            out.append(f"<li>{inline(s[6:])}</li>"); i+=1; continue
        if s.startswith("- ") or s.startswith("* "):
            out.append(f"<li>{inline(s[2:])}</li>"); i+=1; continue
        if re.match(r"^\d+\.\s", s):
            out.append(f"<li>{inline(re.sub(r'^\\d+\\.\\s','',s))}</li>"); i+=1; continue
        if s=="---": out.append("<hr>"); i+=1; continue
        if s=="": i+=1; continue
        out.append(f"<p>{inline(s)}</p>"); i+=1
    if in_code: out.append("</pre>")
    return "\n".join(out)

PAGES = [
    ("index.html","Home","home"),
    ("syllabus.html","syllabus","syllabus"),
    ("notes.html","notes","notes"),
    ("questions.html","questions","questions"),
    ("mock-tests.html","mock tests","mock"),
    ("teaching.html","teaching","teaching"),
    ("revision.html","revision","revision"),
    ("glossary.html","glossary","glossary"),
]

NAV = [
    ("index.html","Home","home"),
    ("syllabus.html","syllabus","syllabus"),
    ("notes.html","notes","notes"),
    ("questions.html","questions","questions"),
    ("mock-tests.html","mock test","mock"),
    ("teaching.html","teaching","teaching"),
    ("revision.html","revision","revision"),
    ("glossary.html","glossary","glossary"),
]

def nav_html(active):
    links="".join(f'<a class="link {"active" if a==active else ""}" href="{u}">{n}</a>' for u,n,a in NAV)
    return f'<nav><div class="wrap"><span class="brand">🎓 CITS · Computer Software</span>{links}</div></nav>'

def page(title, active, body, subtitle=""):
    sub = f'<p class="page-sub">{subtitle}</p>' if subtitle else ""
    return f"""<!DOCTYPE html><html lang="hi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · CITS Computer Software Applications</title>
<style>{CSS}</style></head><body>
{nav_html(active)}
<div class="wrap">
<div class="section">
<h2 class="page-title">{title}</h2>
{sub}
{body}
</div>
</div>
<footer><b>CITS — Computer Software Applications</b> · BharatSkills · हिंदी medium · NSQF Level-5<br>
सामग्री bazaar skills के आधिकारिक पाठ्यक्रम पर आधारित · 2026</footer>
</body></html>"""

# ---- Home page (custom) ----
def build_home():
    cards = [
        ("📘","syllabus.html","c-blue","Syllabus","पूरा course का syllabus, 7 modules, objectives, परीक्षा संरचना","जानें →"),
        ("📝","notes.html","c-green","notes","7 modules का विस्तृत हिंदी नोट्स — concept, उदाहरण, code","जानें →"),
        ("✏️","questions.html","c-purple","question practice","question bank pattern के अनुसार अभ्यास, उत्तर और व्याख्या","जानें →"),
        ("🏁","mock-tests.html","c-red","mock tests","2 sets पूर्ण mock papers, उत्तर और अंकन संदर्भ","जानें →"),
        ("🧑‍🏫","teaching.html","c-orange","teaching methodology","प्रशिक्षक training: शिक्षण-पद्धति, पाठ-योजना टेम्पलेट","जानें →"),
        ("🔁","revision.html","c-teal","revision","परीक्षा-पूर्व त्वरित पुनरावृत्ति, अनिवार्य बिंदु","जानें →"),
        ("📚","glossary.html","c-pink","glossary","हिंदी-अंग्रेज़ी शब्द-कोश, सभी modules के terms","जानें →"),
    ]
    card_html="".join(f'<div class="card {cls}"><div class="ic">{ic}</div><h3>{t}</h3><p>{d}</p><a class="go" href="{u}">{go}</a></div>' for ic,u,cls,t,d,go in cards)
    mods=[("MODUL 1","Network Architecture","layering, protocols, LAN, नेटवर्क सुरक्षा","#"),
          ("MODUL 2","Database Concepts","DBMS, RDBMS, SQL, MySQL","#"),
          ("MODUL 3","Introduction to JavaScript","variables, loops, functions, DOM","#"),
          ("MODUL 4","PHP","server-side script, file ops, MySQL, Cookie/Session","#"),
          ("MODUL 5","Advanced Excel","functions, VLOOKUP, pivot table, VBA, Power BI","#"),
          ("MODUL 6","OOP & Java","OOP concepts, Java basics, AWT","#"),
          ("MODUL 7","Python","data structures, functions, modules, exceptions","#")]
    mod_html="".join(f'<div class="mod"><span class="n">{n}</span><h4>{t}</h4><p>{d}</p></div>' for n,t,d,_ in mods)
    body=f"""
<div class="hero">
  <h1>CITS Computer Software Applications</h1>
  <p>भारत सरकार BharatSkills के आधिकारिक पाठ्यक्रम पर आधारित, <b>हिंदी medium</b> का पूर्ण study वेबसाइट — syllabus, notes, practice, mock tests, teaching method और revision सब एक जगह।</p>
  <div class="badges">
    <span class="badge">1 वर्ष course</span>
    <span class="badge">NSQF Level-5</span>
    <span class="badge">7 modules</span>
    <span class="badge">हिंदी medium</span>
  </div>
</div>
<div class="section" style="padding-top:30px">
  <h2>Website का संरचना</h2>
  <p class="page-sub">आइए, निम्नलिखित sections में study करें:</p>
  <div class="grid">{card_html}</div>
</div>
<div class="section">
  <h2>7 Modules का अवलोकन</h2>
  <p class="page-sub">course के सात modules:</p>
  <div class="mod-list">{mod_html}</div>
</div>
<div class="section">
  <h2>कैसे study करें</h2>
  <div class="box note"><span class="t">💡 अध्ययन का क्रम</span>
  <ol>
    <li>पहले <a href="syllabus.html">syllabus</a> पढ़ें — परीक्षा में क्या आता है समझ लें</li>
    <li>modules के क्रम में <a href="notes.html">notes</a> पढ़ें</li>
    <li>प्रत्येक module के बाद <a href="questions.html">question practice</a> करें</li>
    <li>सभी सीख लेने के बाद <a href="mock-tests.html">mock tests</a> से self-test लें</li>
    <li>परीक्षा-पूर्व <a href="revision.html">revision</a> और <a href="glossary.html">glossary</a> देखें</li>
  </ol>
  </div>
</div>
"""
    return page("Home","home",body)

# ---- content pages ----
def build_content(active, title, subtitle, md_files):
    parts=[]
    for f in md_files:
        md=f.read_text(encoding="utf-8")
        parts.append(md_to_html(md))
    body="\n<hr>\n".join(parts)
    return page(title, active, body, subtitle)

# generate
(WEB/"index.html").write_text(build_home(), encoding="utf-8")
print("✓ index.html")

syllabus = BASE/"01_syllabus/01_syllabus_hindi.md"
(WEB/"syllabus.html").write_text(build_content("syllabus","syllabus — पूर्ण पाठ्यक्रम","course का पूर्ण syllabus, 7 modules, सीखने के उद्देश्य और परीक्षा संरचना",[syllabus]), encoding="utf-8")
print("✓ syllabus.html")

notes = sorted((BASE/"02_notes").glob("*.md"))
(WEB/"notes.html").write_text(build_content("notes","notes — 7 modules का विस्तृत हिंदी"," आधिकारिक पाठ्यपुस्तक का हिंदी व्याख्यान: concepts, उदाहरण, code, अनिवार्य बिंदु", notes), encoding="utf-8")
print("✓ notes.html")

questions = sorted((BASE/"03_question_practice").glob("*.md"))
(WEB/"questions.html").write_text(build_content("questions","question practice — अभ्यास","question bank pattern के अनुसार MCQ + theory, उत्तर और हिंदी व्याख्या", questions), encoding="utf-8")
print("✓ questions.html")

mocks = sorted((BASE/"04_mock_tests").glob("*.md"))
(WEB/"mock-tests.html").write_text(build_content("mock","mock tests — 2 sets","पूर्ण mock papers, उत्तर और अंकन संदर्भ", mocks), encoding="utf-8")
print("✓ mock-tests.html")

tm = (BASE/"05_teaching_methodology/01_teaching_methodology_notes.md").read_text(encoding="utf-8")
lp = (BASE/"05_teaching_methodology/02_lesson_plan_template.md").read_text(encoding="utf-8")
(WEB/"teaching.html").write_text(build_content("teaching","teaching methodology + पाठ-योजना","प्रशिक्षक training: शिक्षण-प्रतिमान, कक्षा-प्रबंधन, मूल्यांकन + पाठ-योजना टेम्पलेट",
    [Path("/tmp/tm.md"),Path("/tmp/lp.md")]) if False else page("teaching methodology + पाठ-योजना","teaching",
    md_to_html(tm)+"\n<hr>\n"+md_to_html(lp),"प्रशिक्षक training: शिक्षण-प्रतिमान, कक्षा-प्रबंधन, मूल्यांकन + पाठ-योजना टेम्पलेट"), encoding="utf-8")
print("✓ teaching.html")

rv = (BASE/"06_revision/01_revision_notes.md").read_text(encoding="utf-8")
gl = (BASE/"06_revision/02_glossary_hindi_english.md").read_text(encoding="utf-8")
(WEB/"revision.html").write_text(page("revision — त्वरित पुनरावृत्ति","revision",
    md_to_html(rv),"परीक्षा-पूर्व त्वरित पुनरावृत्ति, अनिवार्य बिंदु"), encoding="utf-8")
print("✓ revision.html")
(WEB/"glossary.html").write_text(page("glossary — हिंदी-अंग्रेज़ी शब्द-कोश","glossary",
    md_to_html(gl),"सभी modules के प्रचलित terms, हिंदी और अंग्रेज़ी में"), encoding="utf-8")
print("✓ glossary.html")

print("\nWEBSITE DONE ->", WEB)
