import argparse, html, io, json, re, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
course=json.loads((ROOT/'course.json').read_text())['studios']
cases=json.loads((ROOT/'fixtures/jung-ai/cases.json').read_text())
css=(ROOT/'lecture-assets/deck.css').read_text()
js=(ROOT/'lecture-assets/deck.js').read_text()
assert [w['number'] for w in course]==list(range(15))
assert len({w['summary'] for w in course})==15
assert all(len(w['work'])==4 and len(w['criteria'])==4 and len(w['flow'])==3 and len(w['contrast'])==2 for w in course)
assert all((ROOT/'chapters/source'/w['source']).is_file() for w in course if w['source'])
assert len(list((ROOT/'chapters/source').glob('[0-9]*.md')))==14
citation='https://github.com/nikbearbrown/jung-ai/tree/cf8cce2680730daed5ee540b20b320ee32a4e286'
madison='https://github.com/nikbearbrown/madison'
e=html.escape
files={}
def slug(w): return (w['source'] or '00-start-here.md').removesuffix('.md')
def label(w): return f"{w['number']:02} · {w['title']}"
def a(path,text): return f'<a href="{e(path)}">{e(text)}</a>'
def link(path,text): return f'[{text}]({path})'
def mklist(items): return '\n'.join(items)+'\n'
def out(name,body): files[name]=body if body.endswith('\n') else body+'\n'
def paths(w):
 s=slug(w)
 return f'chapters/{s}.md',f'lectures/{s}.html',f'labs/{s}.md',f'assignments/{s}.md'
def cards(values, numbered=False):
 return '<div class="grid'+(' flow' if numbered else '')+'">'+''.join(
   '<article class="card step">'+(f'<span class="number">{i+1}</span>' if numbered else '')+
    f'<h3>{e(title)}</h3><p>{e(text)}</p></article>'
    for i,(title,text) in enumerate(values))+'</div>'
def specimens(w):
 return '<div class="grid specimens">'+''.join(
   '<article class="card step"><p class="kicker">'+('A · Existing pattern' if i==0 else 'B · Alternative')+
   '</p><h3>'+e(title)+'</h3><div class="specimen"><p class="sample-meta">JUNG AI · TEACHING EXAMPLE</p>'+
   ''.join('<p class="specimen-line">'+e(line)+'</p>' for line in sample if line)+
   '</div></article>' for i,(title,sample) in enumerate(zip(w['contrast'],w['specimens'])))+'</div>'
def slide(k,title,body,notes,dark=False):
 return f'<section class="slide{" dark" if dark else ""}" aria-roledescription="slide" data-title="{e(title)}" data-notes="{e(notes)}"><p class="kicker">{e(k)}</p><h{"1" if dark else "2"} tabindex="-1">{e(title)}</h{"1" if dark else "2"}>{body}<p class="deck-foot">Northeastern University · College of Engineering · Design Engineering</p></section>'
def deck(w):
 chapter,lecture,lab,assignment=paths(w)
 n=w['number']; title=label(w)
 s=[
 slide('Nina Harris · Design for Non-Designers',w['focus'],f'<div class="wipe"></div><p class="intro">{e(w["lecture_point"])}</p><p>{e(title)}</p>', 'Begin with the audience’s task. Explain the design concept before opening Jung AI or discussing the assignment.',True),
 slide('01 · Contrast','Same project. Different design choices.',specimens(w)+f'<p class="activity">{e(w["question"])}</p>','Reveal A. Take a prediction before revealing B. Ask for one visible feature that supports the answer. Avoid treating a preference as proof.'),
 slide('02 · Look for the consequence','What changes for the person using it?',f'<p class="intro">{e(w["summary"])}</p>'+cards([('Worked choice',w['worked'][0]),('Evidence and limits',w['worked'][1])]),'Ask learners to name the action that changed. Have them point to the copy, state or evidence rather than use a generic compliment.'),
 slide('03 · Diagram','Follow the decision',cards(list(zip(w['flow'],['Identify the starting input or situation.','Locate the choice or check that can change the result.','State the outcome and how a reviewer can see it.'])),True),'Reveal one step at a time. Ask for a counterexample at the middle step. Draw a missing handoff if no one can name what moves forward.'),
 slide('04 · Critique','What is the evidence?',f'<p class="activity">{e(w["question"])}</p>'+cards([('Observe','Say what you actually saw or what the supplied source says.'),('Interpret','Explain what it might mean. Name what would change your judgment.')]),'Give pairs one minute. Call on a disagreement and distinguish taste, observed behavior and a verifiable constraint.'),
 slide('05 · Apply','Try it on another draft',cards([('First move',w['work'][0]),('Next move',w['work'][1])]),'Keep this a short lecture exercise, not the worked demo. Collect one response, then hand over to Nik Bear.'),
 slide('06 · Handoff','See it built, then try it yourself',f'<p class="intro">{e(w["demo_output"])}</p><p>{a("../"+lab,"In-class lab: Nik Bear builds the Jung AI example")}</p><p>{a("../"+assignment,"Student assignment: one week to apply the method")}</p>','Stop the deck here. Use the lab run sheet and actual tools for the demo. Do not present fixture output as a live model result.')
 ]
 return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
  f'<title>{e(title)} · Design Engineering</title><style>{css}</style></head><body><main aria-label="{e(title)}">{"".join(s)}</main>'
  '<progress id="progress" aria-label="Slide progress" max="7" value="1"></progress><nav id="viewer" aria-label="Slide controls">'
  '<button id="back">Previous</button><output id="status" aria-live="polite"></output><button id="next" class="primary">Next / Reveal</button>'
  '<select id="jump" aria-label="Go to slide"></select><button id="toggle" aria-expanded="false" aria-controls="notes">Notes</button><button id="full">Full screen</button></nav>'
  f'<aside id="notes" hidden aria-label="Presenter notes"></aside><script>{js}</script></body></html>')
grading=r"""# Weekly assignments and grading

Chapter 0 is a practice assignment. Each of Weeks 1–14 has a separate 100-point assignment, normally due **one week after the lab**. Canvas supplies confirmed dates; the two final presentation groups use the same final submission deadline. The worked lab is not a graded deliverable.

- **80 points: requirements.** Four published criteria worth 20 points each. A submission that meets the requirements earns 80 before the relative-quality score. Incomplete or uncheckable evidence cannot be replaced by polish.
- **20 points: relative quality.** Compare work on the **same assignment** across routes. Use its specific quality criterion. Like the previous Branding & AI rubrics, compare judgment, strategic clarity, craft, and the value of the evidence. These score bands describe how work compares, not quotas.
- **20:** Standout judgment or execution relative to comparable work; the refinement materially improves the result.
- **15:** Strong and professional; a clear rationale and purposeful refinement go beyond the checklist.
- **10:** Solid; design or technical choices are coherent and the evidence is useful.
- **5:** Meets basics, with limited differentiation or refinement.
- **0:** No reasonable basis to award quality points.

Public publishing is optional. Students may submit privately via course-approved access. Course-level weighting and late policy are not set by this draft. Do not apply old dates or penalties from the Canvas export.
"""
intro='# Design Engineering\n\nFaculty review draft · Course adapted from *The Creative Engineer* and Branding & AI.\n\n**Chapter** is the reading and TL;DR. **Lecture** is Nina Harris’s animated HTML deck. **Lab** is Nik Bear’s live, worked Jung AI demo with Madison. **Assignment** is what students do over the following week on their own project or an approved variant. The classroom lab is not the hand-in.\n\n'+link('fixtures/jung-ai/README.md','Jung AI teaching sandbox')+' · '+link('assignments/README.md','Grading')+' · '+link('instructor-notes.md','Instructor notes')+' · '+link('downloads/design-engineering-decks.zip','Download all lecture decks and the review packet')+'\n'
table=['','| Chapter | TL;DR | Lecture | Lab | Assignment |','| --- | --- | --- | --- | --- |']
indexes={k:[f'# {title}','',body,''] for k,title,body in [
 ('chapters','Chapters','The reading and TL;DR. Each chapter links Nina’s lecture, Nik Bear’s live lab and the student assignment. [Copied book source](source/README.md).'),
 ('lectures','Lectures · Nina Harris','Open the HTML files locally, or [download the course packet](../downloads/design-engineering-decks.zip). Use Next or the arrow keys to reveal ideas. The Notes button shows presenter notes. Reduced-motion settings are respected.'),
 ('labs','Labs · Nik Bear','Use the simplified [Jung AI teaching build](../fixtures/jung-ai/README.md) live, fixing one concrete issue with Madison each week. The lab is not the graded assignment.'),
 ('assignments','Assignments','')]}
rows=[]
case_seq=['sage-method','sage-method','sage-method','sage-method','sparse','explorer-creator','explorer-creator','planted','sage-method','planted','planted','sparse','sage-method','explorer-creator','planted']
for w in course:
 n=w['number']; num=f'{n:02}'; name=label(w)
 chapter,lecture,lab,assignment=paths(w)
 table.append(f"| {link(chapter,name)} | {w['summary']} | {link(lecture,'Nina’s lecture')} | {link(lab,'Live lab')} | {link(assignment,'Practice' if n==0 else 'Week '+str(n)+' assignment')} |")
 for item in (chapter,lecture,lab,assignment):
  k,local=item.split('/')
  indexes[k].append(f"- {link(local,name)}"+(f": {w['summary']}" if k=='chapters' else ''))
 rows.append('<tr>'+''.join(f'<td>{value}</td>' for value in (a(chapter,name),e(w['summary']),a(lecture,'Lecture'),a(lab,'Lab'),a(assignment,'Assignment')))+'</tr>')
 refs=link('source/'+w['source'],'Companion book reading') if n else link(madison,'Madison setup and download')
 out(chapter,f"""# {name}

**TL;DR:** {w['summary']}

## Lecture · Nina Harris
{link('../'+lecture,'Design for Non-Designers: open Nina’s HTML deck')}. {w['lecture_point']}

## In-class lab · Nik Bear
{link('../'+lab,'Open the live Jung AI demo run sheet')}. {w['demo_output']}

## Student assignment
{link('../'+assignment,'Open the full assignment')}. {w['assignment_title']}. {'Practice before Week 1.' if not n else 'One week after the lab, with the date confirmed in Canvas.'}

## Reading
{refs}. The companion reading is preserved separately; follow the course assignment below the lecture and lab, not any old submission instructions in the reading.
""")
 out(lecture,deck(w))
 cid=case_seq[n]
 c=next(x for x in cases if x['id']==cid)
 focus=w['focus']
 out(lab,f"""# In-class lab {num} · {focus}

**Instructor:** Nik Bear · **Project:** Jung AI · **Toolkit:** Madison · **Format:** live demo, not slides · **Time box:** about 20 minutes.

## Before class

- Open the {link('../fixtures/jung-ai/demo.html','offline result-card demo')}, the {link('../fixtures/jung-ai/cases.json','small synthetic dataset')}, and a chat with {link(madison,'Madison')} loaded. Use the offline case selector **{cid}**. The offline card is a prepared fixture, never a live model result.
- Keep one window on the input, another on the output you can inspect. Use Figma only where available and useful; the pre-worked example needs no API key or external posting.
- Ask learners to predict: {w['question']}

## Run the worked example

1. **Orient (3 min).** Say what Jung AI is meant to do: help a writer compare brand copy with an intended voice and see the supporting phrases. Results describe the writing, not the person. Read the sample aloud: “{c['input']}”
2. **Build (8 min).** Begin with `Madison {w['command']}`. {w['lab_demo']}
3. **Inspect (5 min).** Open the prepared contrast. Expected handoff: {w['demo_output']} Show the input and exact output together, identify what you decided, and name what this run cannot establish. If live behavior differs, keep that result separate and explain what you checked.
4. **Give students the next move (4 min).** Open the {link('../'+assignment,'student assignment')}; point to the first milestone, the artifact to submit, and the quality criterion before they leave.

Prepared result for the chosen fixture: **{c['verdict']}**. {c['next']}

## Prepared checkpoint · example artifact

- **Worked choice or result:** {w['worked'][0]}
- **Evidence and boundary:** {w['worked'][1]}

Edit this example in class as the live run warrants. Do not present hypothetical observations as actual user feedback.

## If something breaks

Use the labeled fixture and demonstrate the same inspection manually. Explain what the fixture shows and what was not executed live. Never turn a simulated result into a claim of successful AI execution.
""")
 rt='\n'.join(f'- **{k}:** {v}' for k,v in zip(['Creative','Creative Engineer','Engineering'],w['routes']))
 tasks='\n'.join(f'{i}. **{r}.** {v}' for i,(r,v) in enumerate(zip(['Start','Build','Check','Package'],w['work']),1))
 bases='\n'.join(f'| {crit} | {req} | 20 |' for crit,req in zip(w['criteria'],w['requirements']))
 out(assignment,f"""# {'Practice assignment' if not n else 'Week '+str(n)+' assignment'} · {w['assignment_title']}

{link('../'+chapter,'Chapter')} · {link('../'+lecture,'Nina’s lecture')} · {link('../'+lab,'Nik Bear’s worked example')} · {link('README.md','Grading guide')}

**When:** {'Before Week 1; practice only' if not n else 'One week after the in-class lab. Canvas confirms the date'}. **Points:** {'Ungraded readiness check' if not n else '100 (80 core + up to 20 relative quality)'}.

## Why you’re doing this

{w['summary']} In the lab, Nik Bear demonstrates a simplified version on Jung AI. Use the same method on your own project or an approved variant. Do not submit the class demo unchanged.

## How to start and what to do

{tasks}

Suggested pacing: first two days, lock the input and scope; middle of the week, make and check the artifact; final two days, revise, verify access and prepare evidence. Use the smallest case that can test the idea. If a tool is unavailable, label any substitute or simulation.

## Choose an implementation route

{rt}

The evidence standard is identical. A design route can show a real supervised AI step separately from a clickable prototype; identify that boundary. A technical route still needs a reviewer-facing task, state, or outcome.

## What to submit

Use one document or repo landing page with named links in this order: **artifact**, **input and output**, **check or observation**, **decision/revision**, and **contribution note**. Include the versions or exact steps needed by an unfamiliar reviewer. Share privately if appropriate. Remove personal data, access tokens and unrelated chat history. Before you submit, open the links as a reviewer and verify that your claims correspond to something they can inspect.

## {'Readiness checklist' if not n else 'Core rubric · 80 points'}

| Criterion | Evidence for full credit | {'Reference score' if not n else 'Points'} |
| --- | --- | ---: |
{bases}

{'For practice, treat each row as ready or not ready; the scores are illustrative.' if not n else 'For each row: **20** if the listed evidence is complete, usable and checkable; **15** if substantially met with a minor gap; **10** if partially met or hard to reproduce; **5** if there is a fragment or assertion with little usable evidence; **0** if absent or inaccessible. Completion cannot be inferred from polish.'}

## {'What stronger practice looks like' if not n else 'Relative quality · up to 20 points'}

**What stands out for this assignment:** {w['quality']}

{'Use this as a self-check, not a grade.' if not n else 'Use the class comparison bands in the [grading guide](README.md) (5 / 10 / 15 / 20; zero if no evidence). Compare the quality and rationale of the work, not how much code, how many screens, or which tools were used.'}

## Before hand-in

- Can a person open and inspect the artifact without asking you for access?
- Is it clear what you did, what AI did, and what you verified?
- Have you separated actual behavior from simulations, aspirations and assumptions?
""")
out('README.md',intro+'\n## Course map\n'+'\n'.join(table))
for k,lines in indexes.items():
 out(k+'/README.md',(grading+'\n## Weekly assignments\n\n'+'\n'.join(lines[4:])) if k=='assignments' else mklist(lines))
out('design-engineering-preview.html',f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Design Engineering · Course Map</title><style>{css}table{{width:100%;border-collapse:collapse;background:white}}td,th{{text-align:left;padding:.65em;border-bottom:1px solid #aaa;vertical-align:top}}th{{background:#000;color:#fff}}.table-wrap{{overflow-x:auto}}</style></head><body><main><header class="slide dark" style="min-height:0"><p class="kicker">Northeastern University · College of Engineering · Faculty review draft</p><h1>Design Engineering</h1><p class="intro">Read the chapter. Watch Nina teach. See Nik Bear build Jung AI live. Take a week to build your own version.</p></header><p>{a('fixtures/jung-ai/demo.html','Open the Jung AI teaching sandbox')}</p><div class="table-wrap"><table><thead><tr><th scope="col">Chapter</th><th scope="col">TL;DR</th><th scope="col">Lecture</th><th scope="col">Lab</th><th scope="col">Assignment</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div></main></body></html>""")
serialized=json.dumps(cases,ensure_ascii=True).replace('<','\\u003c')
out('fixtures/jung-ai/demo.html',f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Jung AI teaching sandbox</title><style>{css}#result{{margin-top:1rem}}.demo li{{margin:.35em 0}}.toolbar label{{display:inline-block;margin:.3em .65em .3em 0}}</style></head><body><main class="demo"><header><p class="kicker">Jung AI · classroom build</p><h1>Voice evidence, not a personality verdict.</h1><p class="intro">This sandbox displays prepared fictional examples. It does not call a model, assign a validated score, save your copy, or post anywhere.</p></header><div class="toolbar"><label>Case <select id="case"></select></label><label>Layout <select id="layout"><option>Evidence first</option><option>Label first</option></select></label><button id="check">Check quoted phrases</button></div><section id="result" class="card" aria-live="polite"></section><p id="inspection" class="barrier" aria-live="polite">Picker results are illustrative; exact phrase presence is not proof of meaning.</p><noscript>Enable JavaScript to compare prepared cards. <a href="cases.json">Read case data</a>.</noscript></main><script>
const examples={serialized};const pick=document.querySelector('#case'), layout=document.querySelector('#layout'), result=document.querySelector('#result'), inspection=document.querySelector('#inspection');
examples.forEach(v=>pick.add(new Option(v.id,v.id)));
function current(){{return examples.find(x=>x.id===pick.value)}}
function add(tag,text){{const el=document.createElement(tag);el.textContent=text;result.append(el)}}
function render(){{const c=current();result.replaceChildren();add('h2',layout.selectedIndex===0?'Source copy':c.verdict);add('blockquote',c.input);add('p','Intended voice: '+c.intended);if(layout.selectedIndex===0)add('h3',c.verdict);c.signals.forEach(([tag,quote,why])=>add('p',tag+': “'+quote+'” · '+why));add('p','Next decision: '+c.next);inspection.textContent='Picker results are illustrative; exact phrase presence is not proof of meaning.'}}
pick.addEventListener('change',render);layout.addEventListener('change',render);
document.querySelector('#check').addEventListener('click',()=>{{const c=current(),missing=c.signals.filter(([,q])=>!c.input.includes(q));inspection.textContent=missing.length?'FAIL · '+missing.map(([,q])=>q).join(', ')+' does not occur in the input.':!c.signals.length?'UNKNOWN · There are no source phrases to check.':'PASS · Every displayed phrase occurs in the input. This does not verify the label.'}});
render();
</script></body></html>""")
out('fixtures/jung-ai/README.md',f"""# Jung AI · one project through the course

[Jung AI’s reference repo]({citation}) describes Nina’s design work and an earlier local copy-scoring prototype. This independent classroom build preserves the core task: compare a piece of copy with an intended brand voice and show the signals behind the reading. It does not claim to run the production workflow or establish the validity of Jungian labels or confidence scores.

- [Offline result-card demo](demo.html): select a case, switch label-first/evidence-first, and check quoted phrases.
- [Synthetic case data](cases.json): single, mixed, sparse and deliberately planted overclaim cases.
- In class, Nik Bear works on this project with [Madison]({madison}). Madison is the toolkit, not the product. Model output from a live run is separate from the offline fixture.
- Students make their own corresponding artifact during the week; for classwork no public posting, scraping, private data or paid API access is required.

The four fixture cards are intentionally small and textual. They are a teaching scaffold, not a validated 12-class benchmark. The course-only uncertainty state is not a claim that the original service emits that exact label.
""")
z=io.BytesIO()
with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
 pack={**files,'fixtures/jung-ai/cases.json':(ROOT/'fixtures/jung-ai/cases.json').read_text(),
 'evidence-templates.md':(ROOT/'evidence-templates.md').read_text(),
 'instructor-notes.md':(ROOT/'instructor-notes.md').read_text()}
 for p in sorted((ROOT/'chapters/source').rglob('*')):
  if p.is_file(): pack[str(p.relative_to(ROOT))]=p.read_bytes()
 for path,body in sorted(pack.items()):
  info=zipfile.ZipInfo('design-engineering/'+path)
  info.compress_type=zipfile.ZIP_DEFLATED
  archive.writestr(info,body)
ap=argparse.ArgumentParser()
ap.add_argument('--check',action='store_true')
args=ap.parse_args()
outputs={**{k:v.encode() for k,v in files.items()},'downloads/design-engineering-decks.zip':z.getvalue()}
for path,body in outputs.items():
 p=ROOT/path
 if args.check: assert p.read_bytes()==body,path
 else:
  p.parent.mkdir(parents=True,exist_ok=True)
  p.write_bytes(body)
for path,body in files.items():
 links=(re.findall(r'\]\(([^)]+)\)',body) if path.endswith('.md') else re.findall(r'href="([^"]+)"',body))
 for dest in links:
  if '://' in dest or not dest.split('#')[0]: continue
  assert ((ROOT/path).parent/html.unescape(dest.split('#')[0])).exists(),(path,dest)
assert sum(key.startswith('lectures/') and key.endswith('.html') for key in files)==15
assert all(files[paths(w)[1]].count('aria-roledescription="slide"')==7 for w in course)
assert all(any(q not in c['input'] for _,q,_ in c['signals'])==(c['id']=='planted') for c in cases)
print('Verified 15 lectures (105 slides), 15 lab run sheets, 14 graded assignments, one practice assignment, and package links.')
