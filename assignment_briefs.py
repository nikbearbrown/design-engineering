"""Render student-facing briefs from course and assignment-specific data."""
from pathlib import Path
import json

DETAILS=json.loads((Path(__file__).resolve().parent/'assignment-details.json').read_text())
PART_POINTS=(8,8,4)
assert len(DETAILS)==15
assert [d['week'] for d in DETAILS]==list(range(15))
assert sum(PART_POINTS)*4==80
for d in DETAILS:
    assert len(d['parts'])==len(d['quality'])==4
    assert len(d['bring']) >= 3 and len(d['pitfalls']) >= (3 if d['week'] >= 2 else 2)
    assert len(d['starter'].splitlines()) >= 4
    assert all(len(p['checks'])==3 and p['example'] and p['deliverable'] for p in d['parts'])
    assert len(set(d['quality']))==4

def render_brief(w, chapter, lecture, lab):
    n=w['number']
    detail=DETAILS[n]
    label=f'Week {n} assignment' if n else 'Chapter 0 practice'
    when='One week after the corresponding lab; Canvas confirms the actual deadline.' if n else 'Before Week 1.'
    if n==14: when='Both final presentation groups use the same deadline; see Canvas and the syllabus.'
    heading='Grading at a glance' if n else 'Readiness at a glance'
    total='100 points (80 requirements + up to 20 relative quality)' if n else 'Ungraded'
    index=f"[Chapter](../{chapter}) · [Nina’s lecture slot](../{lecture}) · [Nik Bear’s worked lab](../{lab}) · [Grading guide](README.md)"
    body=[
        f'# {label} · {w["assignment_title"]}', '', index, '',
        f'**When:** {when} **Points:** {total}.', '',
        '## What you are building and why', '',
        w['summary'], '', detail['purpose'], '',
        ('This is your own practice run. The classroom demonstration shows the procedure but does not establish your setup.' if not n else
         'The Jung AI lab demonstrates the method. Use your own project or an instructor-approved variant for the assignment. Do not submit the worked demo unchanged.'), '',
        '## Start here', '',
        'Gather these before you begin:', '',
        *[f'- {x}' for x in detail['bring']], '',
        f'**Scope for this assignment:** {detail["scope"]}', '',
        'If you are stuck, return to the worked lab and reproduce its smallest step on a safe sample before expanding. If access blocks a tool, report the exact blocker, use the course-approved route, and label what is simulated or unverified.', '',
        '## Choose your implementation route', '',
        *[f'- **{k}:** {v}' for k,v in zip(('Creative','Creative Engineer','Engineering'),w['routes'])], '',
        'Use the same task and rubric whichever route you choose. Do not drop a required comparison or check because one route builds less code. A mock interface and a genuine AI run are different artifacts; label both.', '',
        '## Assignment instructions', '',
    ]
    for i,(part,title) in enumerate(zip(detail['parts'],w['criteria']),1):
        body += [f'### Part {i}. {title}'+(' (20 points)' if n else ''),'']
        for j,(p,value) in enumerate(zip(part['checks'],PART_POINTS),1):
            body += [f'{j}. {p}'+(f' **({value} pts)**' if n else '')]
        body += ['',f'**Illustrative example, not a result to copy:** {part["example"]}', '',
                 f'**Deliverable:** {part["deliverable"]}', '']
    body += ['## Copyable starting template', '', 'Use this to open a blank page. It is a starting structure, not a substitute for the four deliverables.', '', '```text', detail['starter'], '```', '']
    body += [f'## {heading}', '']
    if n:
        body += ['| Part | Full-credit standard | Points |','| --- | --- | ---: |']
        body += [f'| {i}. {crit} | {req} | 20 |' for i,(crit,req) in enumerate(zip(w['criteria'],w['requirements']),1)]
        body += ['| **Core total** | All four parts above | **80** |', '',
                 'Each part shows its three scored checks (8 + 8 + 4). A complete, checkable item earns its listed points; useful but incomplete evidence earns partial credit. Missing, inaccessible, or unsupported evidence does not earn points for that item. Do not count visual polish as a substitute for evidence.', '',
                 '### Relative quality (up to 20 points)', '',
                 f'**What stands out on this assignment:** {w["quality"]}', '',
                 'Compare judgment, craft and usefulness of evidence within the same assignment, regardless of route. These are quality anchors, not quotas.', '',
                 '| Points | What this looks like on this assignment |','| ---: | --- |',
                 *[f'| {score} | {desc} |' for score,desc in zip((20,15,10,5),detail['quality'])],
                 '| 0 | There is not enough evidence to award quality points. |','']
    else:
        body += ['Review all four parts for access, a verifiable excerpt, a human correction, and honest reporting of limits. Use the checks as practice only; no points are awarded.', '']
    body += [
         '## What not to do', '',
         *[f'- {pitfall}' for pitfall in detail['pitfalls']], '',
         '## Submission checklist', '',
         ('Submit one reviewable document or repo landing page through Canvas. Use the four parts above as headings. Link to artifacts and exact evidence beside the relevant part, rather than relying on a transcript. Open the links from a reviewer’s point of view before submitting. Public posting is not required.' if n else
          'Save one short practice document with the four parts below. Follow the instructor’s hand-in directions if asked to share it; do not publish it.'), '',
         *[f'- [ ] **Part {i}:** {part["deliverable"]}' for i,part in enumerate(detail['parts'],1)], '',
         '- [ ] Note what you did, what AI did, what you checked, and what remains uncertain.',
         '- [ ] Remove private inputs, secrets and unrelated conversation history. Verify the instructor can open any retained links.', '',
         '## Where this goes next', '', detail['next'], '',
    ]
    return '\n'.join(body)
