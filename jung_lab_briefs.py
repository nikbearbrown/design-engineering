"""Self-contained classroom scripts. Optional sources are intentionally last."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
LABS=json.loads((ROOT/'jung-lab-briefs.json').read_text())
assert [b['n'] for b in LABS]==list(range(15))
assert len({b['title'] for b in LABS})==15
for b in LABS:
    assert len(b['steps'])==3 and all(b[k] for k in ('summary','intro','input','prompt','pass','fail','expected'))

def link(text,path): return f'[{text}]({path})'

def standalone(w, lecture, assignment, plan, original, cite):
    n=w['number']; b=LABS[n]
    runnable={
        1:'workbench/studio.html?week=01',
        3:'workbench/original-evidence.html?week=03',
        4:'workbench/studio.html?week=04',
        5:'workbench/original-evidence.html?week=05',
    }
    ui=(link('Open the optional browser demo',runnable[n])+'. ' if n in runnable else '')
    optional=''
    if n in (4,7,9,10,11,14):
        optional=f"Optional local replay: `python3 labs/workbench/run.py {n:02}` from the course folder. This is classroom code, not a fresh run of the original scorer."
    if n==10:
        optional+=" For the deliberately weak control, run `python3 labs/workbench/run.py --check weak` and expect one failed test; `--check scoped` should pass all three tests."
    probe=""
    if n in (3,5,8,9,10,11,13):
        probe=" If a peer is available, write down their first response and whether you gave them a hint. Otherwise mark the human check **not run** or explicitly label a solo walkthrough."
    lines=[
        f"# Lab {n:02} · {b['title']}","",
        "**In-class worked example · Nik Bear · about 20 minutes.** This is not the student hand-in.","",
        "## 1. Executive summary","",
        b['summary'],"",
        "## 2. Introduction: what already exists","",
        "**The project:** Jung AI is a local prototype for reviewing the apparent brand voice of a piece of writing. Madison is the AI toolkit we use to work on that project.","",
        b['intro'],"",
        f"**Connection to Nina’s lecture:** {link(plan['principle'],'../'+lecture)}. No prior lab is required.","",
        "## 3. Methods: how we’ll do it","",
        f"**Starting data, supplied here:** {b['input']}","",
        f"**Tools and access:** Use `Madison {plan['command']}` in a supported assistant to draft or critique. Keep a scratch note or whiteboard for the comparison and final decision. {ui}No paid API credits, prior files, or clone are required for the in-page walkthrough. An actual Madison run needs an accessible host; if unavailable, work through the supplied example by hand and mark Madison **not run**.","",
        "**Work it live:**","",
        *[f"{i}. {step}" for i,step in enumerate(b['steps'],1)],"",
        f"**What to record:** Keep a short row with input or case, where it came from (provided fictional example, saved Jung AI result, or new observation), what actually ran, and your decision. Do not collect personal details.{probe}","",
        "**Copyable instruction for Madison** (include this lab’s starting data):","",
        "\x60\x60\x60text",b['prompt'],"\x60\x60\x60","",
    ]
    if optional: lines.extend([optional,""])
    lines += [
      "## 4. Evaluation: how we’ll tell if it works","",
      f"- **Pass:** {b['pass']}",
      f"- **Fail or revise:** {b['fail']}",
      f"- **Worked outcome to compare against:** {b['expected']}","",
      f"**Next:** {link('Open the separate student assignment','../'+assignment)}. Students use the same method on their own project. The output of this demonstration is not their submission.","",
      "## Optional sources and verification","",
      f"- {link('Original Jung AI artifact',cite+original['source'])}",
      f"- {link('Recorded evidence and scope of verification','workbench/original-evidence.html?week='+str(n).zfill(2))}",
      f"- {link('Instructor verification record','workbench/UPSTREAM.md')}",
      f"- **What the original work does not establish:** {original['limit']}",""
    ]
    return "\n".join(lines)
