"""Jung AI course workbench. Synthetic local records only. No network or model calls."""
import argparse
import json
import re
import sys
import unittest
from pathlib import Path

HERE=Path(__file__).resolve().parent
STAGES=json.loads((HERE/'stages.json').read_text())
COPY=STAGES[0]['start']['text']
PHRASE=STAGES[0]['finish']['observed_phrase']
ABSENT=STAGES[0]['start']['claimed_phrase']
IRRELEVANT='repeat the review'  # literal match, paired with an unsupported Hero interpretation
SHORT=STAGES[4]['start']['input']
TOKENS=STAGES[5]['finish']
PRIVATE='CLASSROOM-NOT-FOR-LOG'

def input_state(text):
    if len(text)>5000:
        return 'too_long'
    if len(re.findall(r'\b[\w’]+(?:-[\w’]+)*\b',text))<20:
        return 'too_short'
    return 'eligible'

def quote_check(source, phrase, weak=False):
    return bool(phrase) if weak else bool(phrase) and phrase in source

def route_context(intents):
    known={'sage','creator','explorer'}
    if not intents or set(intents)-known:
        return {'status':'stop','load':[],'reason':'approved_reference_missing'}
    ordered=list(dict.fromkeys(intents))
    return {'status':'ready','load':['source-span.md',*[f'{x}.md' for x in ordered]]}

def handoff(text,phrase):
    state=input_state(text)
    if state!='eligible':
        return {'stage':'input','status':state,'candidate_evaluated':False}
    if not quote_check(text,phrase):
        return {'stage':'source_check','status':'blocked','candidate_evaluated':True}
    return {'stage':'human_review','status':'awaiting_review','candidate_evaluated':True,
            'check':'exact_span_present','judgment':'relevance_not_verified'}

def approve(h, role, decision, receipts):
    if h['status']!='awaiting_review':
        return 'blocked'
    if role!='brand-editor':
        return 'unauthorized'
    if decision!='approve':
        return 'declined'
    receipts.append({'owner_role':role,'decision':'approved','scope':'local_review_draft','destination':'none'})
    return 'approved'

def safe_trace(run, stage, status, reason, raw_copy):
    return {'run_id':run,'stage':stage,'status':status,'reason':reason}

def report_week(week, raw=None):
    if week==0:
        return {'planted_phrase_exists':quote_check(COPY,ABSENT),'corrected_phrase_exists':quote_check(COPY,PHRASE)}
    if week==1:
        return {'before':STAGES[1]['start'],'after':STAGES[1]['finish'],'interactive':'studio.html?week=01'}
    if week in (2,12,13):
        return {'starter':STAGES[week]['start'],'worked':STAGES[week]['finish']}
    if week==3:
        return {'layout_a':'label → source phrase → revise','layout_b':'source phrase → label → revise',
                'controls':STAGES[3]['finish']['comparison_controls'],'observation':'pending live reviewer'}
    if week==4:
        result={'short_input':handoff(SHORT,PHRASE),'normal_input':handoff(COPY,PHRASE)}
        if raw is not None: result['supplied_input']=input_state(raw)
        return result
    if week==5:
        token=TOKENS['mixed']
        return {'Result':token,'Review queue':token,'distinct_unknown':TOKENS['unknown']}
    if week==6:
        return {'scoped':route_context(['sage','creator']),'unavailable':route_context(['invented-reference'])}
    if week==7:
        return {'supported':handoff(COPY,PHRASE),'planted':handoff(COPY,ABSENT)}
    if week==8:
        return {'scope':STAGES[8]['finish'],'storyboard':[handoff(COPY,PHRASE),handoff(SHORT,PHRASE)]}
    if week==9:
        h=handoff(COPY,PHRASE); receipts=[]
        cases=[('wrong_role',h,'assistant','approve'),('declined',h,'brand-editor','decline'),
               ('bad_source',handoff(COPY,ABSENT),'brand-editor','approve'),('allowed',h,'brand-editor','approve')]
        return {'cases':{k:approve(v,r,a,receipts) for k,v,r,a in cases},'local_receipts':receipts}
    if week==10:
        return {'exact':quote_check(COPY,PHRASE),'absent':quote_check(COPY,ABSENT),
                'exact_but_irrelevant':{'phrase':IRRELEVANT,'proposed_archetype':'Hero','literal_match':quote_check(COPY,IRRELEVANT)},
                'needs_human_review':'A human must judge relevance; source presence does not prove the phrase supports the proposed archetype.'}
    if week==11:
        v=[('R-11a','input','not_scored','too_short','Too short to start scoring. Try a longer sample.'),
           ('R-11b','scoring','scoring_unavailable','service_not_available','Scoring unavailable. No interpretation was made.'),
           ('R-11c','interpretation','unknown','insufficient_support','No clear lead. Review the source or revise the draft.')]
        return {'machine':[safe_trace(run,stage,status,reason,PRIVATE) for run,stage,status,reason,_ in v],
                'human':[{'status':status,'message':msg} for _,_,status,_,msg in v]}
    if week==14:
        receipts=[]
        checks={
            'short_input_refuses': handoff(SHORT,PHRASE)['candidate_evaluated'] is False,
            'exact_phrase_reaches_review':handoff(COPY,PHRASE)['status']=='awaiting_review',
            'absent_phrase_stops':handoff(COPY,ABSENT)['status']=='blocked',
            'decline_emits_no_receipt':approve(handoff(COPY,PHRASE),'brand-editor','decline',receipts)=='declined' and not receipts}
        return {'checks':checks,'scope':'classroom teaching runner only','human_signoff':'pending'}

class EvidenceTests(unittest.TestCase):
    weak=False
    def test_expected_phrase(self):
        self.assertTrue(quote_check(COPY,PHRASE,self.weak))
    def test_absent_phrase_rejected(self):
        self.assertFalse(quote_check(COPY,ABSENT,self.weak))
    def test_irrelevant_literal_match_is_not_semantic_proof(self):
        self.assertTrue(quote_check(COPY,IRRELEVANT,self.weak))
        self.assertIn('human',report_week(10)['needs_human_review'].lower())

class WorkbenchTests(unittest.TestCase):
    def test_refusal_without_scorer_and_max_length(self):
        self.assertEqual(report_week(4)['short_input']['candidate_evaluated'],False)
        self.assertEqual(input_state('x'*5001),'too_long')
        self.assertEqual(input_state(' '.join(['test']*20)),'eligible')
    def test_context_scope_and_missing(self):
        r=report_week(6)
        self.assertEqual(r['scoped']['load'],['source-span.md','sage.md','creator.md'])
        self.assertEqual(r['unavailable'],{'status':'stop','load':[],'reason':'approved_reference_missing'})
    def test_approval_no_auto_publish(self):
        r=report_week(9)
        self.assertEqual(list(r['cases'].values()),['unauthorized','declined','blocked','approved'])
        self.assertEqual(len(r['local_receipts']),1)
        self.assertEqual(r['local_receipts'][0]['destination'],'none')
    def test_omits_private_input_and_marks_unknown(self):
        r=report_week(11)
        self.assertNotIn(PRIVATE,json.dumps(r))
        self.assertEqual(len({x['status'] for x in r['machine']}),3)
    def test_checked_release_is_not_signed(self):
        r=report_week(14)
        self.assertTrue(all(r['checks'].values()))
        self.assertEqual(r['human_signoff'],'pending')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('week',type=int,nargs='?',choices=range(15))
    p.add_argument('--text',help='Optional custom input for week 04 only; use synthetic text.')
    p.add_argument('--check',choices=['weak','scoped','all'])
    a=p.parse_args()
    if a.check:
        EvidenceTests.weak=a.check=='weak'
        loader=unittest.TestLoader()
        suite=loader.loadTestsFromTestCase(EvidenceTests)
        if a.check=='all': suite.addTests(loader.loadTestsFromTestCase(WorkbenchTests))
        return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1
    if a.week is None: p.error('supply a week (00–14) or --check')
    if a.text is not None and a.week!=4: p.error('--text requires week 04')
    print(json.dumps(report_week(a.week,a.text),ensure_ascii=False,indent=2))
    return 0
if __name__=='__main__':
    sys.exit(main())
