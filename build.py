import argparse, hashlib, html, json, re, subprocess
from pathlib import Path
P=Path(__file__).resolve().parent
old=json.loads((P/'course.json').read_text())
STUDIOS=old['studios']
assert [w['number'] for w in STUDIOS]==list(range(15))
assert all(len(w['requirements'])==4 and len(set(w['requirements']))==4 for w in STUDIOS)
TITLES=['Nina: Design for Non-Designers','Nik Bear: Madison AI Lab','Student Lab Assignment']
originals={p.name for p in (P/'chapters/source').glob('[0-9]*.md')}
assert originals=={w['source'] for w in STUDIOS if w['source']}
assert len(originals)==14
assert len({w['summary'] for w in STUDIOS})==15
assert all(8 <= len(w['summary'].split()) <= 31 for w in STUDIOS)
assert len(list((P/'chapters/source/examples').rglob('*.*')))==5
def name(w): return w['source'] or '00-start-here.md'
def esc(s): return html.escape(s)
def line(s): return ' '.join(s.splitlines())
def a(url,label): return f'<a href="{esc(url)}">{esc(label)}</a>'
def label(w): return f"{w['number']:02} · {w['title']}"
m=['# Design Engineering','','Faculty review draft. Chapter 0 is onboarding; Weeks 1–14 each have a graded lab. The original book is a separate project.','','[Chapters](chapters/README.md) · [Assignments and grading](assignments/README.md) · [Instructor notes](instructor-notes.md) · [Offline review preview](design-engineering-preview.html)','','## How a chapter works','','1. **Nina: Design for Non-Designers.** Learn a design principle through a concrete comparison and a short critique.','2. **Nik Bear: Madison AI Lab.** Watch Nik Bear conduct a live, hands-on example, from input to output to human check. This is a demonstration, not slides.','3. **Student Lab Assignment.** Apply the same method to your own project. Each week has its own deliverables and relative quality criterion.','', 'Choose Creative, Creative Engineer, or Engineering according to the work each week. All three routes meet the same evidence standard. Use [Madison](https://github.com/nikbearbrown/madison); you do not build it. Figma is optional where supported.','','## Chapter and assignment index','','| Chapter | TL;DR | Assignment |','| --- | --- | --- |']
children=['# Chapters','','Each chapter starts with Nina’s lesson, continues with Nik Bear’s live Madison demo, and ends with the related student lab. The adapted course chapters can change independently of the [copied source chapters](source/README.md).','']
index=['# Weekly assignments and grading','','Chapter 0 is a practice run. Weeks 1–14 each use a 100-point rubric: **80 points for requirements, up to 20 for relative quality**. The four checklist items are each worth 20 points. A complete submission that meets the requirements earns 80 points before the quality score. Incomplete items earn partial or no credit; polish does not replace missing evidence.','', '## Relative quality: up to 20 points','','Compare work on the **same weekly assignment** across the three routes, using the published quality criterion. Judge clarity, craft, strategic thinking and the quality of the student’s own reasoning and evidence where relevant. Use strong class examples to calibrate judgments, not a forced ranking or fixed quota. More code, more slides, or a paid tool does not count as better work.','','| Quality points | How to distinguish the work |','| --- | --- |','| 0–5 | Little beyond the basic requirements, or weak reasoning or polish in the parts that matter. |','| 6–10 | Coherent choices and sound execution; some evidence of refinement. |','| 11–15 | Strong, specific judgment, convincing evidence and a meaningful revision or unusually clear communication. |','| 16–20 | Exceptional for this assignment; craft, insight or evidence materially improves the result. Reserve full marks for unusually strong work. |','','Example: all four requirements met (80), plus 12 quality points = 92/100. Missing or non-verifiable evidence cannot be replaced by an assertion. Any lateness, assignment weighting, exam or final grade policy is pending course approval; do not apply unrelated film penalties.','','## Assignments','']
out={}
sections=[]
for w in STUDIOS:
    n=w['number']; slug=w['source'] or '00-start-here.md'; nk=f'{n:02}'; title=label(w)
    filename=f'assignments/{slug}'
    chapter=f'chapters/{slug}'
    nextprev=[]
    if n: nextprev.append('[Previous]('+name(STUDIOS[n-1])+')')
    nextprev.append('[All chapters](README.md)')
    if n < 14: nextprev.append('[Next]('+name(STUDIOS[n+1])+')')
    prompt='Madison '+w['command']
    routes=list(zip(('Creative','Creative Engineer','Engineering'),w['routes']))
    navigation=' · '.join(nextprev)
    if n==0: points='Practice only. Use the four checks below to confirm you are ready for Week 1.'
    else: points='100 points. Four requirements × 20 points = 80. The final 20 points are relative quality. See the [grading guide](README.md#relative-quality-up-to-20-points).'
    extra = {3:"- [Paired COE AI demo layouts and task](../fixtures/coe-resource-demo.md)", 9:"- [Provenance example](source/examples/chapter-09/sources.md)", 10:"- From the course repo root: `python3 chapters/source/examples/chapter-10/checkers.py --weak` (expect one assertion failure), then `python3 chapters/source/examples/chapter-10/checkers.py` (expect all checks to pass). See the [test card](source/examples/chapter-10/test-card.md).", 12:"- [Decision, test and portfolio templates](../evidence-templates.md)"}.get(n,'')
    reading = ('[Copied book chapter](source/'+w['source']+')') if w['source'] else '[Madison downloads and tutorials](https://github.com/nikbearbrown/madison)'
    out[chapter]=f"# {title}\n\n{navigation}\n\n**TL;DR:** {w['summary']}\n\n## {TITLES[0]}\n\n**{w['principle']}**\n\n{w['design']}\n\n## {TITLES[1]}\n\n**Live demo, not slides.** Start with `{prompt}`.\n\n{w['demo']}\n\n{extra}\n\n## {TITLES[2]}\n\n{w['task']}\n\n[Open the full assignment and rubric](../{filename}).\n\n## Supporting reading\n\n{reading}. The course lab and assignment take precedence over any old submission instructions in the reading.\n"
    out[filename]=f"# {'Practice' if not n else 'Week '+str(n)} · {w['title']}\n\n[Chapter and live demo](../{chapter}) · [All assignments](README.md)\n\n{w['task']}\n\n## Choose a route\n\n"+'\n'.join(f'- **{k}:** {v}' for k,v in routes)+f"\n\n## Requirements\n\n{points}\n\n"+'\n'.join(f'- [ ] {x}' for x in w['requirements'])+"\n\n## "+("What good looks like" if not n else "Relative quality (up to 20 points)")+"\n\n"+w['quality']+"\n\n## Submission\n\nProvide a single reviewable link or file with artifact, evidence and a brief note on what you decided, what AI did, and what you checked. Do not include secrets, personal data, or unsupported claims. Use course-approved access; public sharing is optional.\n"
    m.append(f'| [{title}]({chapter}) | {w['summary']} | [{("Practice" if not n else "Week "+str(n)+" lab")}]({filename}) |')
    children.append(f'- [{title}]({slug}): {w["summary"]}')
    index.append(f'- [{title}]({slug})')
    sections.append(f'<details id="week-{n}"'+(' open' if n in (0,3) else '')+f'><summary>{esc(title)}</summary><p><strong>TL;DR:</strong> {esc(w["summary"])}</p><h3>{TITLES[0]}</h3><p><strong>{esc(w["principle"])}</strong> {esc(w["design"])}</p><h3>{TITLES[1]}</h3><p><strong>Live demo, not slides.</strong> <code>{esc(prompt)}</code></p><p>{esc(w["demo"])}</p><h3>{TITLES[2]}</h3><p>{esc(w["task"])}</p><p>'+('Practice only' if n==0 else '80 completion points + up to 20 relative quality points')+'</p><ul>'+''.join(f'<li>{esc(x)}</li>' for x in w['requirements'])+'</ul><p><strong>Quality:</strong> '+esc(w['quality'])+'</p><p>'+a(filename,'Full assignment')+' · '+a(chapter,'Course chapter')+'</p></details>')
out['README.md']='\n'.join(m)+'\n'
out['chapters/README.md']='\n'.join(children)+'\n'
out['assignments/README.md']='\n'.join(index)+'\n'
out['design-engineering-preview.html']='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Design Engineering</title><style>body{margin:auto;padding:2rem 1rem 4rem;max-width:900px;background:#f6f4f1;color:#191919;font:17px/1.6 system-ui,sans-serif}header{background:#171717;color:white;padding:2rem;border-top:8px solid #c51b2b;border-radius:8px}h1{font-size:clamp(2rem,7vw,4rem);margin:.15em 0}summary{cursor:pointer;font-weight:700}details,aside{background:white;border:1px solid #ccc;padding:1rem;border-radius:8px;margin:.7rem 0}h3{font-size:1.1rem;color:#850b1a}a{color:#850b1a}summary:focus-visible,a:focus-visible{outline:3px solid #ab1424;outline-offset:4px}</style><main><header><p>FACULTY REVIEW DRAFT</p><h1>Design Engineering</h1><p>Nina teaches design. Nik Bear demos Madison live. Students do the lab.</p></header><aside>Chapter 0 is onboarding. Every week afterward gets its own graded lab: 80 points for requirements, up to 20 for relative quality. '+a('assignments/README.md','Full grading guide')+'</aside>'+ '\n'.join(sections)+'</main></html>\n'
parser=argparse.ArgumentParser()
parser.add_argument('--check',action='store_true')
args=parser.parse_args()
for path,body in out.items():
    p=P/path
    if args.check: assert p.read_text()==body, f'{path} is stale'
    else:
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(body)
for path,body in out.items():
    if path.endswith('.md'):
        for link in re.findall(r'\]\(([^)]+)\)',body):
            if '://' in link or not link.split('#')[0]: continue
            assert ((P/path).parent/link.split('#')[0]).exists(), (path,link)
print(f'Validated {len(originals)} copied chapters, {len(STUDIOS)} adapted chapters and assignments, and all generated local links.')
