"""Read-only independent coefficient construction and sampled certificate replay.

Does not import the search implementation. Uses marked-block binomial moments,
a different Bezout construction, direct symbolic determinants on small matrices,
and SymPy exact Sturm root counts. One process, no child workers.
"""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[key] = '1'
import argparse
import hashlib
import json
import math
from pathlib import Path
import resource
import signal
import sys
import time
import sympy as sp

sys.set_int_max_str_digits(0)
X=sp.Symbol('x')


def moment_rows(nmax,j):
    # F(n,k) counts partitions with an unordered selection of k marked large blocks.
    bells=[1]
    for n in range(nmax):
        bells.append(sum(math.comb(n,r)*bells[r] for r in range(n+1)))
    F=[]
    rows=[]
    for n in range(nmax+1):
        row=[bells[n]]
        for k in range(1,n//j+1):
            numerator=sum(math.comb(n,r)*F[n-r][k-1]
                          for r in range(j,n+1) if k-1<len(F[n-r]))
            value,remainder=divmod(numerator,k)
            assert remainder==0
            row.append(value)
        F.append(row)
        # E[(1+u)^B] expanded back at u=t-1, with unnormalized counts.
        a=[sum((-1)**(k-l)*math.comb(k,l)*row[k] for k in range(l,len(row)))
           for l in range(len(row))]
        assert all(v>=0 for v in a)
        assert sum(a)==bells[n]
        rows.append(a)
    return rows


def other_bezout(g,f):
    d=max(len(g),len(f))-1
    g=g+[0]*(d+1-len(g));f=f+[0]*(d+1-len(f))
    B=[[0]*d for _ in range(d)]
    # Recover coefficients by (x-y)B = g(x)f(y)-g(y)f(x), descending x-degree.
    for i in range(d,0,-1):
        for k in range(d):
            B[i-1][k]=g[i]*f[k]-f[i]*g[k]+(B[i][k-1] if i<d and k else 0)
    assert all(B[i][k]==B[k][i] for i in range(d) for k in range(d))
    return B


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('run',type=Path)
    ap.add_argument('--seconds',type=int,default=300)
    ap.add_argument('--sturm-through',type=int,default=100)
    args=ap.parse_args()
    start=time.monotonic();cpu=time.process_time()
    os.nice(19)
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('audit budget')))
    signal.alarm(args.seconds)
    resource.setrlimit(resource.RLIMIT_CPU,(args.seconds,args.seconds+1))
    stats={'status':'running','cases':0,'coefficient_rows':0,'direct_determinant_checks':0,
           'sturm_checks':0,'completed_n_by_j':{},'notes':[]}
    try:
        summary=json.loads((args.run/'summary.json').read_text())
        raw=(args.run/'cases.jsonl').read_bytes()
        assert hashlib.sha256(raw).hexdigest()==summary['cases_sha256']
        snapshot=args.run/'research_snapshot.py'
        assert hashlib.sha256(snapshot.read_bytes()).hexdigest()==summary['code_sha256']
        rows=None;last_j=None
        for line in raw.decode().splitlines():
            c=json.loads(line);j,n=c['j'],c['n']
            if j!=last_j:
                rows=moment_rows(summary['completed_n_by_j'][str(j)],j)
                stats['coefficient_rows']+=len(rows)
                last_j=j
            assert c['f']==rows[n] and c['g']==rows[n+1]
            assert c['coefficient_crosscheck'] is True
            if c['strict_bezout_positive']:
                assert all(int(v)>0 for v in c['leading_minors'])
                assert len(c['leading_minors'])==len(c['g'])-1
            else:
                assert c['fallback']['interleaves'] is True
            degree=len(c['g'])-1
            # Independent determinant implementation, all leading minors in small
            # dimensions, sampled rows at larger n to avoid repetitive cubic work.
            if degree<=6 and (n+1<=20 or (n+1)%20==0):
                B=sp.Matrix(other_bezout(c['g'],c['f']))
                determinants=[str(B[:k,:k].det(method='domain-ge')) for k in range(1,degree+1)]
                assert determinants==c['leading_minors']
                stats['direct_determinant_checks']+=1
            if n+1<=args.sturm_through:
                p=sp.Poly.from_list(list(reversed(c['g'])),X,domain=sp.ZZ).sqf_part()
                # count_roots uses exact root isolation/counting, not floating roots.
                count=p.count_roots(-sp.oo,sp.oo)
                assert count==p.degree(),(n,j,count,p.degree())
                stats['sturm_checks']+=1
            stats['cases']+=1
            stats['completed_n_by_j'][j]=n+1
        assert stats['cases']==summary['cases']
        stats['status']='passed'
    except TimeoutError:
        stats['status']='budget_exhausted_partial_audit'
    except Exception as exc:
        stats['status']='failed';stats['error']=repr(exc)
        raise
    finally:
        signal.alarm(0)
        stats.update({'wall_seconds':time.monotonic()-start,'cpu_seconds':time.process_time()-cpu,
                      'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                      'sympy':sp.__version__,'parameters':{'sturm_through':args.sturm_through,
                                                        'seconds':args.seconds}})
        (args.run/'audit.json').write_text(json.dumps(stats,indent=2)+'\n')
        print(json.dumps(stats),flush=True)


if __name__=='__main__':
    main()
