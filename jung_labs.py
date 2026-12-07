"""Render the progressive Jung AI live labs and self-contained workbench."""
import json
from jung_actual import PLANS as ACTUAL, block as original_block
from html import escape
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DIR=ROOT/'labs/workbench'
PLANS=json.loads((ROOT/'jung-lab-plan.json').read_text())
STAGES=json.loads((DIR/'stages.json').read_text())
CITE='https://github.com/nikbearbrown/jung-ai/blob/cf8cce2680730daed5ee540b20b320ee32a4e286/'
MADISON='https://github.com/nikbearbrown/madison'
assert [p['n'] for p in PLANS]==list(range(15))
assert len({p['artifact'] for p in PLANS})==15
assert len({s['key'] for s in STAGES})==15
DYNAMIC=(1,3,4,5)
def md(label,path): return f'[{label}]({path})'
def stage_file(n): return f'{n:02}-{STAGES[n]["key"]}.md'
def render_lab(w,lecture,assignment):
    n=w['number']; plan=PLANS[n]; verified=ACTUAL[n]
    fallback=md('Optional teaching checkpoint','workbench/'+stage_file(n))
    ui=(f" The {md('adapted interactive surface','workbench/studio.html?week='+str(n).zfill(2))} is available if you want to wire the change in class." if n in DYNAMIC else '')
    text=original_block(verified)
    return f'''# Lab {n:02} · {verified["title"]}

**Nik Bear · live Jung AI lab using Madison.** This is the worked class example, not the student hand-in.

**Lecture connection:** {md(plan["principle"],"../"+lecture)}.

{text}
## If you need a no-account teaching fallback

{fallback} shows the proposed change on a small synthetic case.{ui} It is optional and is not evidence of upstream behavior. Mark any live model or student check **not run** if it did not actually happen.

## Then give students their next step

Open the {md("one-week assignment","../"+assignment)}. Apply the same verification or design move to their own project. The instructor’s case and output are not the hand-in.
'''
def stage_docs():
    files={}
    for i,(s,p) in enumerate(zip(STAGES,PLANS)):
        a=json.dumps(s['start'],indent=2,ensure_ascii=False)
        b=json.dumps(s['finish'],indent=2,ensure_ascii=False)
        paths='Run `python3 labs/workbench/run.py '+str(i).zfill(2)+'` from the course root.'
        if i==12:
            paths+=' Open the '+md('input refusal proof',stage_file(4))+' and the '+md('quote-checker proof',stage_file(10))+'.'
        if i==14:
            paths+=' Replay the '+md('workflow check',stage_file(7))+' and '+md('approval boundary',stage_file(9))+' before an instructor signs.'
        if i in DYNAMIC: paths+=' Also open '+md('Week '+str(i)+' interactive surface','studio.html?week='+str(i).zfill(2))+'.'
        files['labs/workbench/'+stage_file(i)]=f"""# Checkpoint {i:02} · {p['title']}

Prepared teaching artifact. Change or rebuild the starter in class. The worked checkpoint is a reference, not evidence of a live model run, a user study, or a release approval. {paths}

## Starting point

```json
{a}
```

## Worked checkpoint

```json
{b}
```

## Show the difference

{s['show']}
"""
    return files

def render_studio(css):
    data=json.dumps(STAGES,ensure_ascii=True).replace('<','\\u003c')
    js=(DIR/'studio.js').read_text()
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Jung AI · Live Lab Workbench</title><style>{css}
form,article,#result{{padding:1rem;margin:1rem 0;background:white;border-left:5px solid #C8102E}}textarea{{display:block;width:100%;min-height:6em;padding:.7em;font:inherit;margin:.6em 0}}label{{display:block}}[hidden]{{display:none!important}}#extras{{display:flex;gap:.5em;flex-wrap:wrap}}#result blockquote{{border-left:4px solid #C8102E;padding-left:1em;margin:1em 0}}#result h2{{font-size:1.45em}}.status{{border:2px solid #444;padding:.4em;display:inline-block}}.monochrome{{filter:grayscale(1)}}
</style></head><body><main><header><p class="kicker">Design Engineering · Jung AI</p><h1>Live lab workbench</h1><p>Prepared synthetic data. No model calls, network destinations, or saved excerpts.</p></header><label for="week">Lab surface</label><select id="week"></select><form id="form"><label for="copy">Draft copy</label><textarea id="copy"></textarea><label id="choice" for="variant">Layout <select id="variant"></select></label><button id="submit" class="primary">Run prepared review</button></form><div id="extras"></div><section id="result" aria-live="polite"></section></main><script type="application/json" id="stage-data">{data}</script><script>{js}</script></body></html>"""
