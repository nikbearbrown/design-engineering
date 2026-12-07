"""Read original Jung AI evidence snapshots. No model calls."""
import argparse,json,re,subprocess,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REV='cf8cce2680730daed5ee540b20b320ee32a4e286'
W='assignments/06a-wrap-your-tool'
A='assignments/04-scale-and-intelligence'
B='assignments/06b-build-the-recipe'
KEYS=('config','brew','copy_modes','ikea','http_refusals','contrast','prompt_context','upstream_chain','steadiness','recipe','test_suite','logs','portfolio','critique','release')
def extract(repo):
 root=Path(repo)
 def git(*args):return subprocess.check_output(['git','-C',str(root),*args],text=True).strip()
 assert git('rev-parse','HEAD')==REV and not git('status','--porcelain','--untracked-files=no')
 def read(s):return (root/s).read_text()
 def load(s):return json.loads(read(s))
 def resp(k):
  d=load(f'{W}/runs/resp-{k}.json'); short={k:d[k] for k in ('run_id','kind','status')}
  if d['status']!='ok':return {**short,'model_calls':d['model_calls'],'word_count':d['word_count']}
  r=d['result'];s=r['scorer']; ev=r['extractor']['evidence']
  assert len(s['scores'])==12 and all(e['phrase'] in r['input']['copy'] for e in ev)
  return {**short,'label':s['label'],'top_two':s['top_two'],'coach_comparison':r['coach']['match'],'quote_count':len(ev),'quotes_present':True,'readings':[{k:x[k] for k in ('top','top_score','second','second_score','label')} for x in d['readings']],'stability':d['stability']['verdict'],'largest_swing':d['stability']['largest_swing'],'swing_archetype':d['stability']['largest_swing_archetype']}
 b=resp('02-real-brand-no-intent');p=resp('03-personal-illustrative-with-intent');s=resp('06-browser-sample')
 rejects=[resp(k) for k in ('01-too-short','04-too-long','05-wrong-copy-type')]
 data=load(f'{A}/runs/analysis.json');c=data['consistency'];ref=data['agreement_with_reference_labels']
 ikea=next(r for r in c['per_text'] if r['brand']=='IKEA')
 assert ikea['label_by_run']==['Confused','Single','Mixed']
 sr=read('assignments/08-visual-identity-and-wireframes/style-guide/contrast-report.md')
 pair=next(x for x in sr.splitlines() if x.startswith('| Deep Red') and '| Ink Blue' in x)
 assert '1.05 : 1' in pair
 engine=read(f'{W}/app/engine.py');scorer=read(f'{A}/pipeline/jung.py')
 assert all(x in scorer for x in ('MIN_WORDS = 20','MAX_CHARS = 5000','LEAD_FLOOR = 50','GAP = 15'))
 assert 'MAX_READINGS = 3' in engine and '12 of 12' in read(f'{A}/tests/error-tests-output.txt')
 fields=[re.findall(r'"([^"]+)"',l) for l in engine.splitlines() if l.strip().startswith(('"me": [','"organization": ['))]
 modes={f[0]:f[1:] for f in fields}
 assert 'portfolio_bio' in modes['me'] and 'website' in modes['organization']
 end=json.loads(read(f'{B}/logs/run-log-data-only.jsonl').splitlines()[-1])
 assert end['model_calls_logged']==0
 final=read('assignments/final-portfolio-presentation/README.md'); critique=read('assignments/11-make-it-yours/friction-log.md')
 assert 'the choice of identity' in final and 'spinner' in critique and 'No classmate' in critique
 return dict(
  config={'archetypes':12,'default_reads':3,'min_words':20,'max_chars':5000,'lead_floor':50,'gap':15},
  brew=b, copy_modes={'copy_types':modes,'wrong_mode_saved_case':rejects[2]},
  ikea={k:ikea[k] for k in ('brand','top_by_run','top_score_by_run','label_by_run','lead_over_second_by_run')},
  http_refusals={'saved_cases':rejects,'too_long_char_count':len(load(f'{W}/runs/req-04-too-long.json')['copy'])},
  contrast={'source_pair':pair,'redesign':'assignments/11-make-it-yours/revised/result-card.svg'},
  prompt_context={'anchor_file':f'{A}/pipeline/prompts/_archetypes.md','role_prompts':[f'{A}/pipeline/prompts/{n}.md' for n in ('extractor','scorer','coach')],'score_count':12},
  upstream_chain={'saved_with_intent':s,'stand_in_no_intent_calls':2,'stand_in_invented_phrase_calls':1},
  steadiness={'personal_saved_case':p,'analysis_counts':{k:c[k] for k in ('texts','runs_each','same_top_and_label_all_3','same_top_archetype_all_3','same_label_all_3','median_largest_score_swing','max_largest_score_swing')},'comparison_not_accuracy':{'matched':ref['top_matches_reference'],'brands':ref['brands']}},
  recipe={'saved_counts':load(f'{B}/data/verified/verification-summary.json')['total'],'saved_end':end['status'],'saved_model_calls':0},
  test_suite={'original_suite':'12 of 12 passed','invented_quote':'stopped after first stand-in extraction call'},
  logs={'refusal_kinds':[r['kind'] for r in rejects],'successful_ambiguity_example':b['label']},
  portfolio={'documented_local':'site, copy-test and screenshots','not_done':['public tool link','hosted site','recorded presentation','published posts']},
  critique={'reported_visual_issue':'At 32 px, the earlier wheel read as a spinner','cell_redesign':'proposed','human_feedback':'none recorded'},
  release={'original_deck':'Assignment 8 identity','new_identity':'recommendation','public_deployment_verified':False})
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('week',nargs='?',type=int,choices=range(15))
 p.add_argument('--repo',type=Path,help='Re-extract all facts from a clean original Jung AI checkout')
 args=p.parse_args()
 saved=json.loads((HERE/'upstream-evidence.json').read_text())
 if args.repo:
  if extract(args.repo)!=saved['saved_source_evidence']:raise SystemExit('Pinned source differs from snapshot')
  print('Verified: pinned source facts match the snapshot.',file=sys.stderr)
 joins={0:'live_one_reading',1:'original_http',2:'original_http',4:'original_http',7:'original_stand_in',9:'original_data_only',10:'original_stand_in',11:'original_http',14:'live_one_reading'}
 result=saved if args.week is None else {'saved_source_evidence':saved['saved_source_evidence'][KEYS[args.week]]}
 if args.week in joins:
  k=joins[args.week];result[k]=saved['independent_checks'][k]
 print(json.dumps(result,indent=2,ensure_ascii=False))
if __name__=='__main__':main()
