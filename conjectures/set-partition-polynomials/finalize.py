"""Validate completed ranges, certificate signs, hashes, and recorded budget."""
import collections
import hashlib
import json
import os
from pathlib import Path
import sys

sys.set_int_max_str_digits(0)
os.nice(19)
root=Path(__file__).resolve().parent
run=root/'results/grid_v3'
s=json.loads((run/'summary.json').read_text())
a=json.loads((run/'audit.json').read_text())
assert s['verdict']=='no_counterexample_in_tested_range' and a['status']=='passed'
assert hashlib.sha256((run/'cases.jsonl').read_bytes()).hexdigest()==s['cases_sha256']
assert hashlib.sha256((run/'research_snapshot.py').read_bytes()).hexdigest()==s['code_sha256']
assert hashlib.sha256((run/'audit_snapshot.py').read_bytes()).hexdigest()==a['code_sha256']
coverage=collections.defaultdict(list)
skipped=[]
vacuous=determinants=nonempty_audit=empty_audit=0
last={}
with (run/'cases.jsonl').open() as f:
    for line in f:
        c=json.loads(line)
        j,n=c['j'],c['n']
        coverage[j].append(n)
        assert c['strict_bezout_positive'] is True
        assert len(c['leading_minors'])==len(c['g'])-1
        assert all(int(p)>0 for p in c['leading_minors'])
        assert len(c['f'])-1==n//j and len(c['g'])-1==(n+1)//j
        if j in last:
            assert c['f']==last[j]
        last[j]=c['g']
        determinants+=len(c['leading_minors'])
        vacuous+=int(len(c['g'])==1)
        if 'g_sturm_skipped' in c:
            skipped.append([n+1,j])
        d=len(c['g'])-1
        if d<=6 and (n+1<=20 or (n+1)%20==0):
            if d:
                nonempty_audit+=1
            else:
                empty_audit+=1
assert set(coverage)==set(range(4,41))
assert all(v==list(range(160)) for v in coverage.values())
assert s['cases']==5920 and a['cases']==5920 and a['coefficient_rows']==5957
assert json.loads((root/'results/tests.json').read_text())['status']=='passed'
wall=cpu=0
for name in ['initial','initial_v2','grid_v3']:
    t=json.loads((root/'results'/name/'summary.json').read_text())
    wall+=t['wall_seconds']
    cpu+=t['cpu_seconds']
timing={k:float(v) for k,v in (line.split() for line in
        (root/'results/final_tests_timing.txt').read_text().splitlines())}
wall+=a['wall_seconds']+timing['real']
cpu+=a['cpu_seconds']+timing['user']+timing['sys']
out={'completion_checks':'passed',
     'grid':{'j_min':4,'j_max':40,'n_min':0,'n_max':160},'pairs':5920,
     'polynomial_parameter_cases':5957,'vacuous_constant_pairs':vacuous,
     'nonconstant_later_polynomials':5920-vacuous,
     'positive_principal_determinants_recorded':determinants,
     'optional_sturm_skips_n_j':skipped,
     'independently_replayed_nonempty_small_matrices':nonempty_audit,
     'independently_replayed_empty_matrices':empty_audit,
     'timed_wall_seconds_including_final_tests':wall,
     'timed_cpu_seconds_including_final_tests':cpu,
     'under_1800_second_allowance':wall<1800 and cpu<1800,
     'single_worker_fraction_of_8_cpus':1/8,
     'coverage_n_upper_by_j':{str(j):160 for j in range(4,41)}}
assert out['under_1800_second_allowance']
assert nonempty_audit+empty_audit==a['direct_determinant_checks']
(root/'results/completion_audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='coverage_n_upper_by_j'},indent=2))
