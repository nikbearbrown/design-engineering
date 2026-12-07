import json, sys
from html import escape as e
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).resolve().parent
data=json.loads((ROOT/'course.json').read_text())
weeks=data['weeks']; assignments=data['assignments']
assert [w[0] for w in weeks]==list(range(15))
assert all(len(w)==9 and all(w[i] for i in (1,3,4,5,6,7,8)) for w in weeks)
assert [a[0] for a in assignments]==[f'A{i}' for i in range(1,7)]
assert sum(a[1] for a in assignments)==100
assert all(w[2].endswith('.md') for w in weeks[1:])
book='https://github.com/nikbearbrown/the-creative-engineer/blob/fa2c1f6988affa99324195ed5fc4aa018f75e00c/chapters/'
madison='https://github.com/nikbearbrown/madison'
md=['# Design Engineering','','Faculty review draft · Adapted from *The Creative Engineer* and the existing Branding & AI course.','','[Instructor notes](instructor-notes.md) · [Evidence templates](evidence-templates.md) · [Standalone preview](design-engineering-preview.html) · [Madison]('+madison+')','','## One course, three routes','','Nina leads Creative and opens every studio with Design for Non-Designers. Nik leads the build, agent behavior and verification labs. Students can change routes week to week; the evidence standard stays the same.','', '- **Creative:** Figma or an approved no-code route plus a real, supervised AI step.', '- **Creative Engineer:** Figma plus a working implementation.', '- **Engineering:** Code-led build with a reviewer-facing journey or result.','','Across all routes: **you decide → AI helps → you check**. Madison is a tool students use, not a tool they build. A simulation is not evidence that the AI ran.','']
h=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Design Engineering · Course review</title><style>body{margin:0;background:#f6f4f1;color:#202124;font:1.03rem/1.65 system-ui,sans-serif}main{max-width:1020px;margin:auto;padding:2rem 1rem 5rem}header{background:#171717;color:white;padding:clamp(1.5rem,5vw,4rem);border-top:8px solid #c51b2b;border-radius:12px}h1{font-size:clamp(2.5rem,8vw,5rem);line-height:1;margin:.35em 0}h2{border-bottom:2px solid #af1023;padding-bottom:.3em;margin-top:2.5rem}a{color:#98091b}header a{color:#fff}nav a{display:inline-block;margin-right:1rem}details,article{background:white;border:1px solid #d9d4ce;border-radius:10px;padding:1rem;margin:.7rem 0}summary{cursor:pointer;font-weight:700}dl{margin:.8em 0}dt{font-weight:700}dd{margin:0 0 .75rem 0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:.75rem}.eyebrow{text-transform:uppercase;letter-spacing:.12em}a:focus-visible,summary:focus-visible{outline:3px solid #b51627;outline-offset:4px}@media print{body{background:white}header{background:white;color:black}details>*{display:block}}</style><main><header><p class="eyebrow">Faculty review draft</p><h1>Design Engineering</h1><p>Design for an audience. Build with AI. Verify what you ship.</p><p>Adapted from <em>The Creative Engineer</em> and Branding &amp; AI.</p></header><nav aria-label="Contents"><a href="#routes">Routes</a><a href="#weeks">Weekly studios</a><a href="#assignments">Assignments</a><a href="#example">Worked example</a></nav><h2 id="routes">One course, three routes</h2><p>Nina leads Creative and opens each studio with Design for Non-Designers. Nik leads the build, agent behavior, and verification labs. Change routes week to week; the evidence standard stays the same.</p><div class="grid"><article><strong>Creative</strong><br>Figma or no-code, plus a real supervised AI step.</article><article><strong>Creative Engineer</strong><br>Design source plus a working implementation.</article><article><strong>Engineering</strong><br>Code-led build with a reviewer-facing journey or result.</article></div><p><strong>You decide → AI helps → you check.</strong> Students use <a href="'+madison+'">Madison</a>; they do not build it. A simulation is not proof that AI ran.</p><h2 id="weeks">Chapter 0 + 14 weekly studios</h2>']
md+=['## Weekly studios','','Open a week below for the lesson, practice route and evidence.','']
labels=['Nina: Design for Non-Designers','Shared lab','Creative','Creative Engineer','Engineering','Evidence to bring']
for n,title,source,*items in weeks:
    link=book+quote(source) if source else madison
    rlabel='Read the companion chapter' if source else 'Download or open Madison'
    md+=[f'### {n:02} · {title}','',f'[{rlabel}]({link})','']+[f'- **{label}:** {value}' for label,value in zip(labels,items)]+['']
    h += [f'<details id="week-{n}"'+(' open' if n in (0,3) else '')+f'><summary>{n:02} · {e(title)}</summary><p><a href="{e(link)}">{rlabel}</a></p><dl>']+[f'<dt>{e(l)}</dt><dd>{e(v).replace(chr(96),"")}</dd>' for l,v in zip(labels,items)]+['</dl></details>']
md+=['## Assignments','','Weights are carried over from the syllabus draft. Dates and any exam are pending course approval.','']
h+=['<h2 id="assignments">Six assignments</h2><p>Draft weights total 100%. Dates, policies and any exam are pending course approval; this is not a Canvas release.</p>']
for k,p,t,w,b,c in assignments:
    md += [f'### {k} · {t} ({p}%)',f'Chapter {w}. {b}',f'**Show:** {c}','']
    h += [f'<article><strong>{k} · {e(t)} ({p}%)</strong><p>Chapter {w}. {e(b)}</p><p><strong>Show:</strong> {e(c)}</p></article>']
md+=['## Review status','','Course draft for instructor review. The companion book is linked at a fixed revision; the modules and assignments in this repository are the course adaptation. No Canvas changes.']
notes=(ROOT/'instructor-notes.md').read_text()
example=notes.split('## Worked thread: COE AI resource finder\n\n')[1].split('\n## Review before')[0]
h+=['<h2 id="example">Worked example: COE AI resource finder</h2>']
for p in example.strip().split('\n\n'):
    if p.startswith('- '): h+=['<ul>']+[f'<li>{e(x[2:])}</li>' for x in p.splitlines()]+['</ul>']
    else: h+=[f'<p>{e(p)}</p>']
h+=['</main></html>']
outputs={'README.md':'\n'.join(md)+'\n','design-engineering-preview.html':'\n'.join(h)+'\n'}
if '--check' in sys.argv:
    for name,value in outputs.items(): assert (ROOT/name).read_text()==value, name+' is stale'
else:
    for name,value in outputs.items(): (ROOT/name).write_text(value)
print(f'Verified {len(weeks)} chapters and {len(assignments)} assignments totaling 100%.')
