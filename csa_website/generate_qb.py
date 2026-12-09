#!/usr/bin/env python3
"""Generate question-bank HTML pages from gap_coverage_question_bank.md"""
import re, html, os

SRC = "/home/user/cits_csa/gap_coverage_question_bank.md"
OUT = "/home/user/cits_csa/csa_website"

NAV = '''<nav class="navbar">
  <div class="nav-inner">
    <a class="brand" href="index.html"><span class="logo">🎓</span>CITS CSA 2027</a>
    <button class="menu-toggle" onclick="document.getElementById('navlinks').classList.toggle('open')">☰</button>
    <ul class="nav-links" id="navlinks">
      <li><a href="index.html">Home</a></li>
      <li><a href="syllabus.html">Syllabus</a></li>
      <li><a class="active" href="bank.html">Question Bank</a></li>
      <li><a href="reports.html">PYQ Reports</a></li>
      <li><a href="about.html">About</a></li>
      <li><button class="theme-btn" onclick="toggleTheme()" title="Theme toggle">🌙</button></li>
    </ul>
  </div>
</nav>'''

FOOT = '''<footer class="footer">
  <div class="ft-links">
    <a href="index.html">Home</a>
    <a href="syllabus.html">Syllabus</a>
    <a href="bank.html">Question Bank</a>
    <a href="reports.html">PYQ Reports</a>
    <a href="about.html">About</a>
  </div>
  <p>CITS — Computer Software Applications · 2027 Exam-Ready · Built for RPSC Programmer & Computer Instructor aspirants</p>
</footer>

<script>
function toggleTheme(){
  const html = document.documentElement;
  const cur = html.getAttribute('data-theme');
  const next = cur === 'dark' ? 'light' : 'dark';
  html.setAttribute('data-theme', next);
  localStorage.setItem('theme', next);
  document.querySelector('.theme-btn').textContent = next === 'dark' ? '☀️' : '🌙';
}
const saved = localStorage.getItem('theme');
if (saved) { document.documentElement.setAttribute('data-theme', saved);
  document.querySelector('.theme-btn').textContent = saved === 'dark' ? '☀️' : '🌙'; }
</script>'''

def clean(t):
    t = re.sub(r'\*\*(.+?)\*\*', r'\1', t)
    t = re.sub(r'`(.+?)`', r'\1', t)
    return html.escape(t.strip())

def parse_bank(path):
    with open(path, encoding='utf-8') as f:
        text = f.read()
    # split at section headers
    sections = {}
    cur = None
    for line in text.splitlines():
        m = re.match(r'^###\s+(.+)$', line)
        if m:
            cur = m.group(1).strip()
            sections[cur] = []
            continue
        if cur and line.strip():
            sections[cur].append(line)
    return sections

def parse_questions(lines):
    qs = []
    cur = None
    # inline options: A. x B. y C. z D. w — correct one wrapped in ** **
    opt_pat = re.compile(r'([A-D])\.\s*(.*?)(?=\s+[A-D]\.|$)')
    for raw in lines:
        line = raw.strip()
        m = re.match(r'^\*\*Q(\d+)\.\*\*\s*(.+)$', line)
        if m:
            if cur: qs.append(cur)
            cur = {'num': int(m.group(1)), 'text': m.group(2), 'opts': {}, 'ans': None, 'exp': None}
            continue
        if cur is None: continue
        m3 = re.match(r'^\*\*Ans:\s*(.+?)\*\*\s*—\s*(.+)$', line)
        if m3:
            cur['ans'] = m3.group(1).strip()
            cur['exp'] = m3.group(2).strip()
            continue
        # option line: only when current has no options yet
        if not cur['opts'] and re.match(r'^[A-D]\.', line):
            found = opt_pat.findall(line)
            for letter, val in found:
                bold = re.search(r'\*\*(.+?)\*\*', val)
                if bold:
                    val = bold.group(1)
                    cur['ans'] = letter
                cur['opts'][letter] = val
    if cur: qs.append(cur)
    return qs

def render_q(q):
    opts_html = "\n".join(
        f'        <li><span class="opt-mark">{k}.</span>{clean(v)}</li>'
        for k, v in q['opts'].items()
    )
    ans_opt = q['ans'] or ''
    ans_html = f'      <div class="ans-box"><span class="ans-label">ANSWER</span><div class="ans-text"><strong>{clean(ans_opt)}</strong> — {clean(q["exp"] or "")}</div></div>'
    return f'''<div class="q-card" id="q{q['num']}">
    <div class="q-head"><span class="q-num">Q{q['num']}</span><div class="q-text">{clean(q['text'])}</div></div>
    <ul class="q-options">
{opts_html}
    </ul>
{ans_html}
  </div>'''

def page(title, icon, tag_class, tag_text, intro, qs):
    chips = "\n".join(f'      <a class="chip" href="#q{q["num"]}">Q{q["num"]}</a>' for q in qs)
    body = "\n".join(render_q(q) for q in qs)
    return f'''<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — CITS CSA 2027</title>
<link rel="stylesheet" href="styles.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>{icon}</text></svg>">
</head>
<body>
{NAV}

<header class="page-header">
  <h1>{icon} {title}</h1>
  <p>{intro}</p>
</header>

<section class="container">
  <div class="chip-row">
{chips}
  </div>
  {body}
</section>

{FOOT}
</body>
</html>'''

def page_multi(title, icon, tag_class, intro, blocks):
    """blocks: list of (anchor, heading, subtitle, questions)"""
    sections = []
    for anchor, heading, subtitle, qs in blocks:
        chips = "\n".join(f'      <a class="chip" href="#{anchor}q{q["num"]}">Q{q["num"]}</a>' for q in qs)
        body = "\n".join(render_q(q).replace(f'id="q{q["num"]}"', f'id="{anchor}q{q["num"]}"') for q in qs)
        sections.append(f'''<section class="container" id="{anchor}">
  <h2 class="section-title">{heading} <span class="count-badge">{len(qs)}</span></h2>
  <p class="section-sub">{subtitle}</p>
  <div class="chip-row">
{chips}
  </div>
  {body}
</section>''')
    return f'''<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — CITS CSA 2027</title>
<link rel="stylesheet" href="styles.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>{icon}</text></svg>">
</head>
<body>
{NAV}

<header class="page-header">
  <h1>{icon} {title}</h1>
  <p>{intro}</p>
</header>

{''.join(sections)}

{FOOT}
</body>
</html>'''

def main():
    sections = parse_bank(SRC)
    # map section names to pages
    targets = {
        'A1. DBMS (Paper-I)': ('qb-dbms.html', '🗄️', 'tag-a', 'DBMS · Paper-I · 89 Questions',
                     'Keys, ER Model, Normalization, SQL, Transactions, Concurrency, Recovery, Indexing, NoSQL, Distributed DBs, Data Warehousing — solved with Hindi/Bilingual explanations.'),
        'A2. Computer Networks (Paper-I)': ('qb-networks.html', '🌐', 'tag-a', 'Computer Networks · Paper-I · 76 Questions',
                     'Topologies, OSI, TCP/IP, Error Detection, IP Addressing, MAC Protocols, Routing, Security & Cryptography — solved with Hindi/Bilingual explanations.'),
        'A3. SAD & Software Engineering (Paper-II)': ('qb-sad.html', '🛠️', 'tag-a', 'SAD & Software Engineering · Paper-II · 56 Questions',
                     'SDLC, Feasibility, Requirements, Design, Testing, CASE/UML, Project Management, Agile/DevOps — solved with Hindi/Bilingual explanations.'),
        'A4. Programming / Java (Paper-II)': ('qb-java.html', '☕', 'tag-a', 'Programming / Java · Paper-II · 56 Questions',
                     'Data Types, Arrays, Strings, Control Statements, OOP, Inheritance, Polymorphism, Exceptions, Multithreading, Collections, JDBC, Servlets/JSP — solved with Hindi/Bilingual explanations.'),
    }
    for name, (fname, icon, tagc, tagtext, intro) in targets.items():
        qs = parse_questions(sections.get(name, []))
        with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f:
            f.write(page(tagtext, icon, tagc, tagtext, intro, qs))
        print(f"{fname}: {len(qs)} questions")

    # Part B — Computer Instructor combined page
    part_b = [
        ('fund', '💻 Computer Fundamentals', 'History, generations, architecture, devices, memory — breadth topics',
         'B1. Computer Fundamentals'),
        ('office', '📊 MS-Office', 'Word / Excel / PowerPoint / Access — shortcuts & functions',
         'B2. MS-Office (Word/Excel/PPT)'),
        ('os', '🖥️ Operating System', 'Processes, kernel, virtual memory, bootstrap, TLB',
         'B3. Operating System'),
        ('dsa', '🧩 DSA', 'Data structures, Big-O, arrays, stacks, recursion',
         'B4. DSA — solved'),
        ('python', '🐍 Python', 'Features, syntax, variables, declarations',
         'B5. Python'),
    ]
    blocks = []
    for anchor, heading, subtitle, sec in part_b:
        qs = parse_questions(sections.get(sec, []))
        blocks.append((anchor, heading, subtitle, qs))
        print(f"qb-ci [{anchor}]: {len(qs)} questions")

    # links section — grab only table rows that contain a URL
    links_lines = sections.get('B6. Other subjects — solved bank links', [])
    link_items = []
    for l in links_lines:
        if l.strip().startswith('|') and 'http' in l:
            cells = [c.strip() for c in l.strip().strip('|').split('|')]
            if len(cells) >= 2:
                subj, url = cells[0], cells[-1]
                link_items.append(
                    f'<li><strong>{html.escape(subj)}:</strong> <a href="{url}">{html.escape(url)}</a></li>')
    links_html = "\n".join(link_items)
    blocks.append(('links', '🔗 Other Subjects — Solved Bank Links', 'C/C++, Web, Cloud, AI/ML, Big Data, Compiler, COA, Digital Electronics solved banks for extra practice', []))
    doc = page_multi('Computer Instructor — Breadth Subjects', '🖥️', 'tag-b',
        'Paper-II Computer Knowledge — Computer Fundamentals, MS-Office, OS, DSA, Python with Hindi/Bilingual explanations, plus solved-bank links for other subjects.', blocks)
    # inject the links list into the links section
    if links_html:
        doc = doc.replace(
            '<h2 class="section-title">🔗 Other Subjects — Solved Bank Links <span class="count-badge">0</span></h2>',
            '<h2 class="section-title">🔗 Other Subjects — Solved Bank Links <span class="count-badge">120+</span></h2>')
        anchor = 'id="links">'
        doc = doc.replace(
            f'''  <div class="chip-row">

  </div>''', f'''  <div class="card"><h3>Solved Bank Links</h3><ul class="link-list">
{links_html}
  </ul></div>''')
    with open(os.path.join(OUT, 'qb-ci.html'), 'w', encoding='utf-8') as f:
        f.write(doc)
    print("qb-ci.html written")

if __name__ == '__main__':
    main()
