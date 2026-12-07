"""Render the progressive Jung AI live labs and self-contained workbench."""
import json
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
    n=w['number']; plan=PLANS[n]
    ui=(f"Open the {md('interactive Week '+str(n)+' surface','workbench/studio.html?week='+str(n).zfill(2))} before class. " if n in DYNAMIC else '')
    dependency=md('Week '+str(n-1)+' checkpoint','workbench/'+stage_file(n-1)) if n else 'no prior course artifact'
    commands=[f'python3 labs/workbench/run.py {n:02}']
    if n==10: commands+=['python3 labs/workbench/run.py --check weak  # expected: one failed test','python3 labs/workbench/run.py --check scoped  # expected: all three tests pass']
    if n==14: commands+=['python3 labs/workbench/run.py --check all']
    contextual=' For the missing-reference variant, use the [local context files](workbench/context/README.md).' if n==6 else ''
    return f"""# Lab {n:02} · {plan['title']}

**Nik Bear · live Jung AI build using Madison.** This is the worked class example, not the student hand-in.

| From Nina’s lecture | What changes in Jung AI | What to show before moving on |
| --- | --- | --- |
| {md(plan['principle'],'../'+lecture)} | {plan['artifact'].capitalize()} | {plan['outcome']} |

**Project reference:** {md(plan['source'],CITE+plan['source'])}. The lab is a safe classroom adaptation of that source, not a change to the original Jung AI repo.

## Get the screen ready

Start from {dependency}. Open the {md('Week '+str(n)+' starter → worked checkpoint','workbench/'+stage_file(n))}. {ui}Load {md('Madison',MADISON)} using an approved assistant. The local workbench does not call any model or external service.{contextual}

## Work it live

1. **Name the design problem (2 min).** Bring back Nina’s question: *{w['question']}* Point to the specific part of the product you will change.
2. **Make the change (8–12 min).** Use `Madison {plan['command']}` for a draft or critique, then make the edit yourself. {plan['live']}
3. **Show the contrast (4–6 min).** {plan['check']}

### Replay the prepared check

From the course repo or unzipped course packet root:

```sh
{chr(10).join(commands)}
```

This command replays course data, not an AI response. Use the visible classroom interface or edit the starter artifact during class, then compare your result with the prepared checkpoint. If live Madison does not run, show the local behavior and mark the model step **not run**.

**What this does not prove:** {plan['limit']}

## Give students their next step

Open the {md('one-week assignment','../'+assignment)}. Point to the part that applies the same method on their own project. They submit their own equivalent artifact and evidence, not the classroom checkpoint.
"""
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
