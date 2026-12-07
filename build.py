import argparse, html, io, json, re, zipfile
from pathlib import Path
from assignment_briefs import render_brief
from jung_labs import PLANS, render_lab, render_studio, stage_docs
from jung_lab_briefs import LABS
from jung_actual import PLANS as ACTUAL, board as original_board, docs as original_docs
ROOT=Path(__file__).resolve().parent
course=json.loads((ROOT/'course.json').read_text())['studios']
cases=json.loads((ROOT/'fixtures/jung-ai/cases.json').read_text())
LAB_DECKS=json.loads((ROOT/'lab-deck-content.json').read_text())
assert [d['n'] for d in LAB_DECKS]==list(range(15))
DESIGN=json.loads((ROOT/'design-theory.json').read_text())
assert len(DESIGN)==15 and all(len(row)==6 for row in DESIGN)
BRIDGES=json.loads((ROOT/'lecture-application-content.json').read_text())
assert len(BRIDGES)==15 and all(len(row)==3 for row in BRIDGES)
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
def application_appendix(w):
 chapter,lecture,lab,assignment=paths(w)
 n=w['number']; title=label(w)
 s=[
 slide('After Nina’s lecture · Application appendix',w['focus'],f'<div class="wipe"></div><p class="intro">How do we apply the design ideas we just discussed to The Creative Engineer, Design Engineering, and Madison?</p><p>{e(title)}</p>', 'Use after Nina’s source lecture. Name one design idea from it, then connect it to practice without reteaching or inventing her theory.',True),
 slide('01 · Contrast','Same project. Different design choices.',specimens(w)+f'<p class="activity">{e(w["question"])}</p>','Reveal A. Take a prediction before revealing B. Ask for one visible feature that supports the answer. Avoid treating a preference as proof.'),
 slide('02 · Look for the consequence','What changes for the person using it?',f'<p class="intro">{e(w["summary"])}</p>'+cards([('Worked choice',w['worked'][0]),('Evidence and limits',w['worked'][1])]),'Ask learners to name the action that changed. Have them point to the copy, state or evidence rather than use a generic compliment.'),
 slide('03 · Three lenses','Apply the idea to our framework',cards(list(zip(['The Creative Engineer','Design Engineering','Madison'],BRIDGES[n])),True),'The book connects design to human judgment; the course turns it into a testable workflow; Madison supports the AI step but does not make the decision. Replace any provisional bridge after the actual lecture when warranted.'),
 slide('04 · Critique','What is the evidence?',f'<p class="activity">{e(w["question"])}</p>'+cards([('Observe','Say what you actually saw or what the supplied source says.'),('Interpret','Explain what it might mean. Name what would change your judgment.')]),'Give pairs one minute. Call on a disagreement and distinguish taste, observed behavior and a verifiable constraint.'),
 slide('05 · Apply','Try it on another draft',cards([('First move',w['work'][0]),('Next move',w['work'][1])]),'Keep this a short application exercise, not the worked demo. Collect one response, then hand over to Nik Bear.'),
 slide('06 · Handoff','See it built, then try it yourself',f'<p class="intro">{e(w["demo_output"])}</p><p>{a("../lab-decks/"+slug(w)+".html","Open Nik Bear’s separate lab process deck")}</p><p>{a("../"+lab,"Open the live run sheet")}</p>','Stop the deck here. Use the lab run sheet and actual tools for the demo. Do not present fixture output as a live model result.')
 ]
 return deck_shell('Application appendix · '+title,s)
def deck_shell(title,s):
 return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
  f'<title>{e(title)} · Design Engineering</title><style>{css}</style></head><body><main aria-label="{e(title)}">{"".join(s)}</main>'
  '<progress id="progress" aria-label="Slide progress" max="7" value="1"></progress><nav id="viewer" aria-label="Slide controls">'
  '<button id="back">Previous</button><output id="status" aria-live="polite"></output><button id="next" class="primary">Next / Reveal</button>'
  '<select id="jump" aria-label="Go to slide"></select><button id="toggle" aria-expanded="false" aria-controls="notes">Notes</button><button id="full">Full screen</button></nav>'
  f'<aside id="notes" hidden aria-label="Presenter notes"></aside><script>{js}</script></body></html>')
def lab_deck(w):
 chapter,lecture,lab,assignment=paths(w)
 n=w['number']; title=f'Lab {n:02} · {LABS[n]["title"]}'; b=LABS[n]; d=LAB_DECKS[n]
 lead=lambda t: f'<p class="intro">{e(t)}</p>'
 prior={
  0:'The copy test returns style scores and quoted evidence.',
  1:'When no target voice is supplied, the tool does not make a target comparison.',
  2:'The actual tool offers a personal mode and an organization mode.',
  3:'The original result can show three readings and the spread between them.',
  4:'The original app checks copy length before scoring.',
  5:'The original identity assigns red and blue to two leading styles.',
  6:'The extractor, scorer, and coach need different context for different jobs.',
  7:'The original pipeline can stop an invented phrase before scoring.',
  8:'The original app records each reading rather than only the winning style.',
  9:'The original recipe combines automated checks with decisions a human still owes.',
  10:'The original source checker verifies literal phrase presence.',
  11:'The original tested server log records state and timing without the sample copy.',
  12:'A local prototype and a hosted production tool are different claims.',
  13:'The project already has a reported wheel-size issue and a proposed redesign.',
  14:'The original final deck distinguishes local proof from unfinished release work.'
 }
 artifact={
  1:'labs/workbench/studio.html?week=01',3:'labs/workbench/original-evidence.html?week=03',
  4:'labs/workbench/studio.html?week=04',5:'labs/workbench/original-evidence.html?week=05'
 }.get(n,'labs/workbench/original-evidence.html?week='+str(n).zfill(2))
 source=a('../'+artifact,'Open the prepared case')
 sheet=a('../'+lab,'Open the full lab run sheet')
 task=a('../'+assignment,'Open the student’s one-week assignment' if n else 'Open the Chapter 0 practice')
 slides=[
  slide('Nik Bear · In-class lab',d['headline'],f'<div class="wipe"></div>{lead(b["summary"])}<p>{e(title)}</p>','Open with what we are doing and why anyone should care. No implementation detail in the first minute.',True),
  slide('02 · Introduction','Start from what exists',lead(prior[n])+f'<p>{source}</p>',b['intro']),
  slide('03 · Methods · Input','Put the case on screen',cards(d['cases'])+f'<p class="legend">{source} · supplied examples, no private copy</p>',b['input']),
  slide('03 · Methods · Process','Work through the steps',cards(d['steps'],numbered=True),' | '.join(b['steps'])),
  slide('03 · Methods · Live handoff','Put Madison to work',f'<p class="activity">{e(b["prompt"])}</p><p>{sheet} · {source}</p><p class="legend">Switch out of the slides and do the demo. If no live model is available, replay the prepared case and mark the model step not run.</p>', 'Have the starting data visible. Say which input and output you will save, what the human will decide, and whether this is a live model run or a replay.'),
  slide('04 · Evaluation','A check that can disagree',cards(d['outcomes'])+f'<p class="legend">{sheet}</p>',f"Pass: {b['pass']} Fail or revise: {b['fail']} Worked outcome: {b['expected']}"),
  slide('Take it into your own project','Your turn',lead('Use the same method on your own case. Submit your own result, rationale, and evidence.')+f'<p>{task}</p><p>{sheet}</p>','The worked Jung AI example is the instructor demo, not what students turn in.')
 ]
 return deck_shell(title,slides)

def lecture_slot(w):
 chapter,lecture,lab,assignment=paths(w)
 deck_path='lab-decks/'+slug(w)+'.html'
 title=label(w)
 return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} · Lecture slot</title><style>{css}</style></head>'
  f'<body><main><section class="slide"><p class="kicker">Design for Non-Designers · Nina Harris</p><h1>{e(title)}</h1>'
  '<p class="intro"><strong>Lecture materials pending.</strong> This is the course slot for Nina’s design lecture, not a finished lecture deck.</p>'
  f'<p>{a("../lecture-appendices/"+slug(w)+".html","Open the post-lecture application appendix")}</p><p>{a("../"+deck_path,"Open Nik Bear’s separate process deck")}</p><p>{a("../"+lab,"Open the live lab run sheet")}</p>'
  '<p class="deck-foot">Northeastern University · College of Engineering · Design Engineering</p></section></main></body></html>')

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
intro='# Design Engineering\n\nFaculty review draft · Course adapted from *The Creative Engineer* and Branding & AI.\n\n**Current review:** [Spring 2027 live course plan, slides, and handouts](spring-2027/README.md). The live meeting starts with the guest; chapters separately have two reading parts.\n\n**Chapter Part A** teaches design theory adapted from Nina Harris’s lectures. **Chapter Part B** is the existing AI theory from The Creative Engineer. The original lecture decks are not included in the public repository. **Application appendix** connects that lecture to The Creative Engineer, Design Engineering, and Madison. **Lab** includes Nik Bear’s animated process deck and the separate run sheet for the live Jung AI demo with Madison. **Assignment** is what students do over the following week on their own project or an approved variant. The classroom lab is not the hand-in.\n\n'+link('fixtures/jung-ai/README.md','Jung AI teaching sandbox')+' · '+link('assignments/README.md','Grading')+' · '+link('instructor-notes.md','Instructor notes')+' · '+link('downloads/design-engineering-decks.zip','Download the lab decks and review packet')+'\n'
table=['','| Chapter | TL;DR | Lecture | Application appendix | Lab | Assignment |','| --- | --- | --- | --- | --- | --- |']
indexes={k:[f'# {title}','',body,''] for k,title,body in [
 ('chapters','Chapters','Each chapter is a two-part reading: **Part A teaches design theory** and **Part B teaches AI theory**. The guest-first meeting agenda is separate. These are readings, not the in-class lab or the student assignment. Original lecture decks remain private.\n\n| Chapter | Part A: Design theory | Part B: AI theory |\n| --- | --- | --- |'),
 ('lectures','Lectures · Nina Harris','The links below are Nina’s lecture slots. Her materials have not yet been incorporated. Use the [application appendices](../lecture-appendices/README.md) after Nina’s lecture, as a bridge into the separate [lab process decks](../lab-decks/README.md). Finalize the bridges when her actual lecture materials arrive.'),
 ('labs','Labs · Nik Bear','Use the simplified [Jung AI teaching build](../fixtures/jung-ai/README.md) live, fixing one concrete issue with Madison each week. The lab is not the graded assignment.'),
 ('assignments','Assignments','')]}
rows=[]
for w in course:
 n=w['number']; num=f'{n:02}'; name=label(w)
 chapter,lecture,lab,assignment=paths(w)
 lab_slides='lab-decks/'+slug(w)+'.html'
 appendix='lecture-appendices/'+slug(w)+'.html'
 table.append(f"| {link(chapter,name)} | {w['summary']} | {link(lecture,'Nina’s lecture slot')} | {link(appendix,'Application bridge')} | {link(lab_slides,'Process slides')} · {link(lab,'Run sheet')} | {link(assignment,'Practice' if n==0 else 'Week '+str(n)+' assignment')} |")
 for item in (chapter,lecture,lab,assignment):
  k,local=item.split('/')
  if k=='chapters':
   bpath='source/'+w['source'] if n else local+'#part-b-ai-theory'
   indexes[k].append(f"| {link(local,name)} | {link('design-theory/'+local,DESIGN[n][0])} | {link(bpath,'Read the AI theory' if n else 'Madison orientation')} |")
  else:
   indexes[k].append(f"- {link(local,name)}")
 rows.append('<tr>'+''.join(f'<td>{value}</td>' for value in (a(chapter,name),e(w['summary']),a(lecture,'Lecture slot'),a(appendix,'Application bridge'),a(lab_slides,'Process slides')+' · '+a(lab,'Run sheet'),a(assignment,'Assignment')))+'</tr>')
 design_title, deck_source, concept, example, exercise, onward=DESIGN[n]
 local=slug(w)+'.md'
 design_path='design-theory/'+local
 b_target='source/'+w['source'] if n else local+'#part-b-ai-theory'
 b_link=link(b_target,'Read Part B: AI theory' if n else 'Read Part B: Madison orientation')
 out('chapters/'+design_path, f"""# {num}A · {design_title}

{link('../README.md','Chapters')} · {link('../'+local,'Chapter overview')} · {link('../'+b_target,'Continue to Part B: AI theory')}

*Teaching source: {deck_source}*

## The design idea

{concept}

## Worked example

{example}

## Try it without AI

{exercise}

## Continue to Part B

{onward}

{link('../'+b_target,'Read Part B: AI theory')}.
""")
 out(chapter,f"""# {name}

**TL;DR:** {w['summary']}

## Part A: Design theory
{link(design_path,design_title)}. Start here for design, branding, or marketing ideas grounded in Nina Harris’s lecture material.

## Part B: AI theory
{b_link if n else 'Madison is a design toolkit you use through an AI assistant. It can draft from a brief, but the person still owns the design decision and checks the result. Use the setup and practice linked below to confirm that the toolkit and host work before the first live lab.'}

## Live class materials
The chapter’s two reading parts do not change the live class sequence: guest discussion, design lecture, then Madison AI lab.

## In-class lab · Nik Bear
{link('../'+lab_slides,'Open the process slides')} · {link('../'+lab,'Open the live demo run sheet')}. {ACTUAL[n]['outcome']}

## Student assignment
{link('../'+assignment,'Open the full assignment')}. {w['assignment_title']}. {'Practice before Week 1.' if not n else 'One week after the lab, with the date confirmed in Canvas.'}

{'' if n else link(madison,'Madison setup and download')}
""".rstrip())
 out(lecture,lecture_slot(w))
 out(appendix,application_appendix({**w,'demo_output':ACTUAL[n]['outcome']}))
 out(lab_slides,lab_deck(w))
 brief=render_lab(w,lecture,assignment)
 out(lab,brief.replace('## 1. Executive summary',link('../'+lab_slides,'Optional projection deck for the live lab')+'\n\n## 1. Executive summary',1))
 out(assignment,render_brief(w,chapter,lecture,lab))
for path,body in stage_docs().items():
 out(path,body)
out('labs/workbench/studio.html',render_studio(css))
out('labs/workbench/original-evidence.html',original_board(css))
out('labs/workbench/UPSTREAM.md',original_docs())
out('README.md',intro+'\n## Course map\n'+'\n'.join(table)+'\n\n'+(ROOT/'related-skills.md').read_text())
for k,lines in indexes.items():
 if k=='labs':
  lines = lines[:4]+['[Original Jung AI evidence panel](workbench/original-evidence.html) · [What actually ran and how to reproduce it](workbench/UPSTREAM.md). Each lab starts with a plain-language executive summary, then explains what already exists, provides the starting data and methods, and names what passes or fails. The case is explained in the lab; the original sources and course workbench are optional.','','| Week and live run sheet | Process slides | Lecture connection |','| --- | --- | --- |']+[f"| {link(paths(w)[2].split('/')[1],str(w['number']).zfill(2)+' · '+v['title'])} | {link('../lab-decks/'+slug(w)+'.html','Open deck')} | {p['principle']} |" for w,p,v in zip(course,PLANS,ACTUAL)]
 out(k+'/README.md',(grading+'\n## Weekly assignments\n\n'+'\n'.join(lines[4:])) if k=='assignments' else mklist(lines))
out('lab-decks/README.md',mklist(['# Lab process decks · Nik Bear','','Open a deck locally or download the course packet. Use Next to reveal steps, Notes for the run cues, and the live links to switch to the demo. These are not Nina’s design lectures.','']+[f'- {link(slug(w)+chr(46)+'html',label(w))}' for w in course]))
out('lecture-appendices/README.md',mklist(['# Application appendices · after Nina’s design lecture','','These decks turn lecture concepts into practice through The Creative Engineer, Design Engineering, and Madison. They are not Nina’s design lectures. Update the bridges against her source materials once they arrive. Use the separate [lab process decks](../lab-decks/README.md) for the live demonstrations.','']+[f'- {link(slug(w)+chr(46)+'html',label(w))}' for w in course]))
out('design-engineering-preview.html',f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Design Engineering · Course Map</title><style>{css}table{{width:100%;border-collapse:collapse;background:white}}td,th{{text-align:left;padding:.65em;border-bottom:1px solid #aaa;vertical-align:top}}th{{background:#000;color:#fff}}.table-wrap{{overflow-x:auto}}</style></head><body><main><header class="slide dark" style="min-height:0"><p class="kicker">Northeastern University · College of Engineering · Faculty review draft</p><h1>Design Engineering</h1><p class="intro">Read the chapter. Nina’s design lecture slots are pending. Use the application appendix after the lecture, then switch to Nik Bear’s process deck for the live Jung AI demo. Take a week to build your own version.</p></header><p>{a('fixtures/jung-ai/demo.html','Open the Jung AI teaching sandbox')}</p><div class="table-wrap"><table><thead><tr><th scope="col">Chapter</th><th scope="col">TL;DR</th><th scope="col">Lecture</th><th scope="col">Application appendix</th><th scope="col">Lab</th><th scope="col">Assignment</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div></main></body></html>""")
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

- [Original Jung AI verification](../../labs/workbench/UPSTREAM.md) and [progressive live-lab map](../../labs/README.md): actual source, saved runs and current checks first; optional teaching adaptations second. [Interactive workbench](../../labs/workbench/studio.html) and [local runner](../../labs/workbench/run.py) share the prepared teaching checkpoints.
- [Offline result-card demo](demo.html): earlier compact overview, not the weekly lab sequence.
- [Synthetic case data](cases.json): single, mixed, sparse and deliberately planted overclaim cases.
- In class, Nik Bear works on this project with [Madison]({madison}). Madison is the toolkit, not the product. Model output from a live run is separate from the offline fixture.
- Students make their own corresponding artifact during the week; for classwork no public posting, scraping, private data or paid API access is required.

The four fixture cards are intentionally small and textual. They are a teaching scaffold, not a validated 12-class benchmark. The course-only uncertainty state is not a claim that the original service emits that exact label.
""")
# Keep weekly slide names consistent in generated files and their references.
WEEKLY_DECK_NAMES = {'12-delivery-professional-evidence.html': 'week-12-personal-branding-and-an-evidence-led-portfolio-neu.html', '08-midterm-defense.html': 'week-08-art-direction-comparison-and-midterm-critique-neu.html', '02-problem-design.html': 'week-02-brand-architecture-and-clear-choices-neu.html', '01-creative-engineer.html': 'week-01-audience-positioning-and-outcomes-neu.html', '00-start-here.html': 'week-00-design-starts-with-a-person-and-a-task-neu.html', '14-final-reviews-synthesis.html': 'week-14-final-critique-revision-tradeoffs-and-transfer-neu.html', '04-interaction-design.html': 'week-04-visual-hierarchy-layout-and-interaction-cues-neu.html', '03-identity-information-architecture.html': 'week-03-jungian-archetypes-as-a-design-lens-neu.html', '09-trust-human-intervention.html': 'week-09-designing-for-trust-without-borrowing-it-neu.html', '10-evaluation-usability.html': 'week-10-accessible-design-and-human-usability-checks-neu.html', '11-operational-constraints.html': 'week-11-copyright-awareness-and-asset-provenance-neu.html', '06-design-context.html': 'week-06-brand-voice-and-storytelling-neu.html', '07-agentic-systems.html': 'week-07-consistency-across-channels-neu.html', '05-design-systems.html': 'week-05-color-typography-and-a-reusable-identity-neu.html', '13-final-reviews-group-one.html': 'week-13-final-critique-review-the-experience-neu.html'}
_DECK_PATH = re.compile(r'(lab-decks/|lectures/|lecture-appendices/)([0-9]{2}-[a-z0-9-]+[.]html)')
def rename_weekly_deck_references(body):
 return _DECK_PATH.sub(lambda m: m[1]+WEEKLY_DECK_NAMES.get(m[2],m[2]),body)
for key,value in list(files.items()):
 stem,sep,name=key.rpartition('/')
 if stem in ('lectures','lab-decks','lecture-appendices') and name=='README.md':
  for old,new in WEEKLY_DECK_NAMES.items():
   value=value.replace('('+old+')','('+new+')')
 newkey=stem+sep+WEEKLY_DECK_NAMES[name] if stem in ('lectures','lab-decks','lecture-appendices') and name in WEEKLY_DECK_NAMES else key
 if newkey!=key: del files[key]
 files[newkey]=rename_weekly_deck_references(value)

z=io.BytesIO()
with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
 pack={**{k:v for k,v in files.items()},'fixtures/jung-ai/cases.json':(ROOT/'fixtures/jung-ai/cases.json').read_text(),
 'evidence-templates.md':(ROOT/'evidence-templates.md').read_text(),
 'instructor-notes.md':(ROOT/'instructor-notes.md').read_text()}
 for p in sorted((ROOT/'labs/workbench').rglob('*')):
  rel=str(p.relative_to(ROOT))
  if p.is_file() and '__pycache__' not in rel and rel not in pack: pack[rel]=p.read_bytes()
 for p in sorted((ROOT/'chapters/source').rglob('*')):
  if p.is_file(): pack[str(p.relative_to(ROOT))]=p.read_bytes()
 for p in sorted((ROOT/'spring-2027').rglob('*')):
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
  if '://' in dest or not dest.split('#')[0].split('?')[0]: continue
  assert ((ROOT/path).parent/html.unescape(dest.split('#')[0].split('?')[0])).exists(),(path,dest)
assert sum(key.startswith('lecture-appendices/') and key.endswith('.html') for key in files)==15
assert sum(key.startswith('lab-decks/') and key.endswith('.html') for key in files)==15
assert all(files['lab-decks/'+WEEKLY_DECK_NAMES[slug(w)+'.html']].count('aria-roledescription="slide"')==7 for w in course)
assert all(any(q not in c['input'] for _,q,_ in c['signals'])==(c['id']=='planted') for c in cases)
print('Verified 15 pending lecture slots, 15 lab decks (105 process slides), 15 lab run sheets, 14 graded assignments, one practice assignment, and package links.')
