"""Instructor evidence panels for the original, unmodified Jung AI repository."""
import json
from html import escape
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PLANS=json.loads((ROOT/'jung-upstream-plan.json').read_text())
PROOF=json.loads((ROOT/'labs/workbench/upstream-evidence.json').read_text())
assert [p['n'] for p in PLANS]==list(range(15))
assert all(p['key'] in PROOF['saved_source_evidence'] and p['extras'] for p in PLANS)
CITE=PROOF['source']['repository']+'/blob/'+PROOF['source']['commit']+'/'
JOIN={0:'live_one_reading',1:'original_http',2:'original_http',4:'original_http',7:'original_stand_in',9:'original_data_only',10:'original_stand_in',11:'original_http',14:'live_one_reading'}
def evidence_link(path):
    return f'[{path}]({CITE+path})'
def block(p):
    n=p['n']
    links='\n'.join('- '+evidence_link(x) for x in [p['source'],*p['extras']])
    return f"""## Start with the original Jung AI evidence: {p['title']}

**What was checked:** {p['checked']}

{links}

Open the [source evidence panel](workbench/original-evidence.html?week={n:02}) or replay the extracted result from the course root:

```sh
python3 labs/workbench/upstream.py {n:02}
```

The replay reads a saved snapshot. It does not call the model. The panel separates saved results, code or design inspection, stand-in integration tests, and the one bounded live run.

## What to build or change with Madison

{p['live']}

**Done when:** {p['outcome']}

**What the evidence does not establish:** {p['limit']}
"""
def docs():
 return """# Original Jung AI verification record

Pinned source: [Jung AI at cf8cce2](https://github.com/nikbearbrown/jung-ai/tree/cf8cce2680730daed5ee540b20b320ee32a4e286). Audited December 7, 2026 UTC. No original repo edits were made.

| What ran | Outcome | Boundary |
| --- | --- | --- |
| Original Python pipeline’s supplied error suite | 12 of 12 expected cases; invented quote stopped after one stand-in extraction call | Built-in stand-in only; no live scoring accuracy claim |
| Original local HTTP app | Config exposed 12 archetypes, three default readings, 20 words and 5,000 characters. All three negative cases returned 422 with zero model calls. A three-reading stand-in success passed the contract and used seven stand-in calls including Coach. | Local app behavior, stand-in responses for accepted input. Checked synthetic copy was absent from that server log only. |
| Original engine, one live reading on fictional copy | Two calls, Extractor and Scorer. Sage 85 / Rebel 55, Single. Exact quoted phrases and contract check passed. | One reading, no intended archetype, no Coach call, not accuracy or reliability evidence |
| Original data-only recipe | 201 saved raw records, 179 verified, 22 rejected. Gates 1 and 2 flagged; stopped after Gate 2 with zero model calls. | Original script’s Gate 0 historical approval wording is not a new human approval. No network collection or publishing. |

The [evidence snapshot](upstream-evidence.json) records the independent checks and extracts limited fields from the source’s saved artifacts; it does not contain pasted client material or full model logs. The [browser panel](original-evidence.html) presents the same data. The older course workbench is a teaching adaptation, not proof of original behavior.

## Reproduce without model calls

- From the **course** root: `python3 labs/workbench/upstream.py 03` shows the actual saved IKEA example. Replace 03 with the lab number for another evidence slice.
- From a clean clone of the **original** repo at the pinned commit: `PYTHONDONTWRITEBYTECODE=1 python3 assignments/04-scale-and-intelligence/tests/run_error_tests.py` runs the supplied stand-in suite. From the course root, add `--repo /path/to/clean/jung-ai` to any evidence command to verify source extraction against that checkout.
- To reproduce the data-only path, use a **disposable original checkout**; from its `assignments/06b-build-the-recipe` folder run `python3 pipeline/run_recipe.py --data-only`. It writes derived files locally, stops before scoring, and is not an authorization to run the full recipe.
- To see the original local app rather than a teaching screen, use the instructions in [Wrap Your Tool](https://github.com/nikbearbrown/jung-ai/tree/cf8cce2680730daed5ee540b20b320ee32a4e286/assignments/06a-wrap-your-tool). Do not trigger a live run unless intentional; their default is three readings, normally six model calls plus an optional Coach call. An upstream branch or current production state may differ.
"""
def board(css):
 jsdata=json.dumps({'weeks':PLANS,'proof':PROOF,'join':JOIN,'cite':CITE},ensure_ascii=True).replace('<','\\u003c')
 js=r"""
 const d=JSON.parse(document.getElementById('data').textContent), $=id=>document.getElementById(id);
 const pick=$('week'), content=$('content');
 function add(root,tag,text){const e=document.createElement(tag);e.textContent=text;root.append(e);return e}
 function evidenceLink(root,path){const a=add(root,'a',path);a.href=d.cite+path;return a}
 d.weeks.forEach((p,i)=>pick.add(new Option(String(i).padStart(2,'0')+' · '+p.title,i)));
 pick.value=String(Math.max(0,Math.min(14,Number(new URLSearchParams(location.search).get('week'))||0)));
 function render(){
  const i=Number(pick.value),p=d.weeks[i],e=d.proof.saved_source_evidence[p.key];
  content.replaceChildren();add(content,'h2',p.title);add(content,'p',p.checked);
  const linkList=add(content,'ul','');[p.source,...p.extras].forEach(path=>evidenceLink(add(linkList,'li',''),path));
  if(i===3){
    const button=add(content,'button','Switch to evidence-first layout');
    const panel=add(content,'section','');
    let flip=false;
    function diagram(){
      panel.replaceChildren();
      const summary=()=>add(panel,'h3','Top archetype: Creator in all three saved runs');
      if(!flip)summary();
      let row=add(panel,'div','');row.className='grid flow';
      e.label_by_run.forEach((label,i)=>{
        const card=add(row,'article','');card.className='card';
        add(card,'h3',label);add(card,'p','Run '+(i+1)+' · Creator '+e.top_score_by_run[i]+' · lead '+e.lead_over_second_by_run[i]);
      });
      if(flip)summary();
      add(panel,'p','Same saved rows and same task. Toggle only the hierarchy; do not imply one version has been user-tested.');
    }
    button.onclick=()=>{flip=!flip;button.textContent=flip?'Switch to label-first layout':'Switch to evidence-first layout';diagram()};diagram();
  }
  if(i===5){
    const toggle=add(content,'button','Toggle monochrome');
    const role=add(content,'div','');role.className='grid';
    [['1ST · solid mark','#8C1D18','■'],['2ND · dashed mark','#1F4E79','▧']].forEach(([label,color,mark])=>{
      const card=add(role,'article','');card.className='card';add(card,'h3',label);
      const symbol=add(card,'p',mark+' '+color);symbol.style.color=color;
    });
    toggle.onclick=()=>role.classList.toggle('mono');
  }
  const saved=add(content,'details','');add(saved,'summary','Inspect extracted source fields');add(saved,'pre',JSON.stringify(e,null,2));
  if(d.join[i]){const k=d.join[i], section=add(content,'details','');add(section,'summary','Inspect independent check · '+k.replaceAll('_',' '));add(section,'pre',JSON.stringify(d.proof.independent_checks[k],null,2))}
  add(content,'h3','Live class change');add(content,'p',p.live);
  add(content,'p','Limit: '+p.limit);
 }
 pick.onchange=render;render();
 """
 return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Original Jung AI evidence</title><style>{css}
pre{{white-space:pre-wrap;overflow-wrap:anywhere;background:#fff;padding:1rem}}#content{{background:#fff;padding:1.4rem}}.mono{{filter:grayscale(1)}}ul a{{overflow-wrap:anywhere}}details{{margin:1em 0}}
</style><main><p class="kicker">Design Engineering · Original Jung AI evidence</p><h1>Actual cases, not generic fixtures</h1><p>Source excerpts and verification results. No model calls from this page.</p><label for="week">Lab </label><select id="week"></select><article id="content" aria-live="polite"></article><noscript>Enable JavaScript or read upstream-evidence.json directly.</noscript></main><script id="data" type="application/json">{jsdata}</script><script>{js}</script></html>"""
