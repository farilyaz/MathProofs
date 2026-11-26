"""Exact finite investigation of set partitions counted by large blocks.

All coefficient vectors are in ascending powers. No numeric root approximations.
Run using the local pinned virtual environment; see README.md.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import platform
import resource
import signal
import sys
import time
from fractions import Fraction

# Certificates contain internally generated exact determinants exceeding Python's
# default decimal conversion limit; no untrusted integer strings are accepted.
sys.set_int_max_str_digits(0)

# Set before importing any mathematical libraries; this program never spawns workers.
for key in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
            'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[key] = '1'
import sympy as sp

ROOT = Path(__file__).resolve().parent
X = sp.Symbol('t')


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add_scaled(out, a, factor, shift=0):
    out.extend([0] * max(0, len(a) + shift - len(out)))
    for i, v in enumerate(a):
        out[i + shift] += factor * v


def generate_block(nmax, j):
    """Decompose by the block containing label 1, with arbitrary block size."""
    rows = [[1]]
    for n in range(1, nmax + 1):
        a = [0]
        for r in range(1, n + 1):
            add_scaled(a, rows[n-r], math.comb(n-1, r-1), int(r >= j))
        rows.append(trim(a))
    return rows


def generate_short(nmax, j):
    """Independent derivative/delay recurrence obtained by inserting label n+1."""
    rows = [[1]]
    for n in range(nmax):
        a = [(i+1)*v for i, v in enumerate(rows[n])]
        for k in range(1, min(j-2, n)+1):
            add_scaled(a, rows[n-k], math.comb(n, k))
        if n >= j-1:
            add_scaled(a, rows[n-j+1], math.comb(n, j-1), 1)
        rows.append(trim(a))
    return rows


def enumerate_partitions(n, j):
    """Direct set partition enumeration via restricted-growth strings."""
    counts = [0]*(n//j+1)
    sizes = []
    def visit(i):
        if i == n:
            counts[sum(size >= j for size in sizes)] += 1
            return
        for b in range(len(sizes)):
            sizes[b] += 1
            visit(i+1)
            sizes[b] -= 1
        sizes.append(1)
        visit(i+1)
        sizes.pop()
    visit(0)
    return trim(counts)


def poly(a):
    return sp.Poly.from_list(list(reversed(a)), X, domain=sp.ZZ)


def bezout(g, f):
    """Integer coefficients of (g(x)f(y)-g(y)f(x))/(x-y).

    Positive definiteness certifies f strictly interleaves g, with equal degrees
    interpreted as f alternating to the left. See THEORY.md for the justification.
    """
    d = max(len(g), len(f))-1
    a, b = list(g)+[0]*(d+1-len(g)), list(f)+[0]*(d+1-len(f))
    matrix = [[0]*d for _ in range(d)]
    for i in range(1, d+1):
        for k in range(i):
            c = a[i]*b[k]-a[k]*b[i]
            for q in range(i-k):
                matrix[i-1-q][k+q] += c
    return matrix


def positive_definite(matrix):
    """Sylvester's criterion, computed by fraction-free Bareiss elimination.

    Returned pivots are EXACT leading principal determinants. Nonpositive means
    this strict certificate failed; it is NOT automatically a weak counterexample.
    """
    a = [r[:] for r in matrix]
    previous, pivots = 1, []
    for k in range(len(a)):
        pivot = a[k][k]
        pivots.append(pivot)
        if pivot <= 0:
            return False, pivots
        for i in range(k+1, len(a)):
            for j in range(i, len(a)):
                numerator = pivot*a[i][j]-a[i][k]*a[k][j]
                value, remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError('Bareiss division not exact')
                a[i][j] = a[j][i] = value
        previous = pivot
    return True, pivots


def sturm_real(a):
    """Independent exact root count, reducing repeated factors first."""
    p = poly(a).sqf_part()
    chain = p.sturm()
    def variation(negative):
        signs = []
        for s in chain:
            v = int(sp.sign(s.LC())) * (-1 if negative and s.degree()%2 else 1)
            if v:
                signs.append(v)
        return sum(x != y for x, y in zip(signs, signs[1:]))
    left, right = variation(True), variation(False)
    return {'squarefree_degree': int(p.degree()), 'v_minus_inf': left,
            'v_plus_inf': right, 'distinct_real_roots': left-right,
            'all_real': left-right == p.degree()}


def exact_fallback(f, g):
    """Classify a failed strict certificate without assuming simple roots.

    Symbolic algebraic real roots include multiplicities; comparisons are exact.
    Any unresolved comparison is an error, not a counterexample.
    """
    fr, gr = sturm_real(f), sturm_real(g)
    if not fr['all_real'] or not gr['all_real']:
        return {'interleaves': False, 'f_sturm': fr, 'g_sturm': gr,
                'reason': 'nonreal_roots'}
    rf, rg = poly(f).real_roots(), poly(g).real_roots()
    if len(rg) == len(rf):
        sequence = list(itertools.chain.from_iterable(zip(rf, rg)))
    elif len(rg) == len(rf)+1:
        sequence = [rg[0]]
        for a,b in zip(rf, rg[1:]):
            sequence.extend([a,b])
    else:
        return {'interleaves': False, 'reason': 'degree_difference'}
    for a,b in zip(sequence, sequence[1:]):
        decision = a <= b
        if decision is sp.false or decision is False:
            return {'interleaves': False, 'reason': 'root_order',
                    'left': str(a), 'right': str(b)}
        if decision is not sp.true and decision is not True:
            raise ArithmeticError('Root comparison unresolved')
    return {'interleaves': True, 'reason': 'weak_exact_root_order'}


def digest(value):
    return hashlib.sha256(json.dumps(value, separators=(',', ':')).encode()).hexdigest()


def run_tests():
    tests = []
    for j in range(2, 9):
        a,b = generate_block(14,j), generate_short(14,j)
        assert a == b
        for n in range(9):
            assert a[n] == enumerate_partitions(n,j)
    tests.append('two recurrences agree for j=2..8,n=0..14; direct enumeration for n=0..8')
    assert generate_block(9,4)[4:] == [[14,1],[46,6],[166,37],[652,225],
                                    [2780,1325,35],[12644,8062,441]]
    tests.append('six published j=4 coefficient rows reproduced')
    controls = [([2,1],[3,4,1],True), ([2,1],[1,1],True),
                ([2,1],[3,1],False), ([1,1],[1,0,1],False)]
    for f,g,expected in controls:
        ok,pivots = positive_definite(bezout(g,f))
        assert ok == expected, (f,g,ok)
        assert exact_fallback(f,g)['interleaves'] == expected
    assert not sturm_real([1,0,1])['all_real']
    assert sturm_real([1,2,1])['all_real']
    assert exact_fallback([1,1],[1,2,1])['interleaves']
    tests.append('positive/negative root-order controls and repeated-root fallback')
    # Cross-check all entries of independent symbolic Bezout construction.
    y = sp.Symbol('y')
    for f,g,_ in controls:
        F,G = poly(f).as_expr(),poly(g).as_expr()
        expr = sp.cancel((G*F.subs(X,y)-G.subs(X,y)*F)/(X-y)).expand()
        matrix = bezout(g,f)
        for i,row in enumerate(matrix):
            for j,v in enumerate(row):
                assert expr.coeff(X,i).coeff(y,j) == v
    for matrix in ([[2,1],[1,2]], [[1,2],[2,1]], [[1,0],[0,0]],
                   [[3,1,2],[1,4,1],[2,1,5]]):
        ok,pivots = positive_definite(matrix)
        direct = [int(sp.Matrix(matrix)[:i,:i].det()) for i in range(1,len(matrix)+1)]
        assert pivots == direct[:len(pivots)]
        assert ok == all(x>0 for x in direct)
    tests.append('Bezout coefficients checked symbolically; Bareiss checked against direct determinants')
    result = {'status':'passed', 'tests':tests, 'sympy':sp.__version__}
    (ROOT/'results'/'tests.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)


def search(args):
    start, cpu_start = time.monotonic(), time.process_time()
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('wall budget')))
    signal.alarm(args.seconds)
    resource.setrlimit(resource.RLIMIT_CPU,(args.seconds,args.seconds+1))
    # Leave ample capacity for the rest of the user's machine.
    try:
        os.nice(19)
    except OSError:
        pass
    out = ROOT/'results'/args.name
    out.mkdir(exist_ok=False)
    manifest = {'started_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),
                'pid':os.getpid(),'python':sys.version,'sympy':sp.__version__,
                'platform':platform.platform(),'logical_cpus':os.cpu_count(),
                'worker_processes':1,'worker_threads':1,'wall_budget_seconds':args.seconds,
                'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                'parameters':vars(args),'environment_threads':{k:os.environ[k] for k in
                    ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS')}}
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    (out/'research_snapshot.py').write_bytes(Path(__file__).read_bytes())
    completed, cases, fallback_count, sturm_count, sturm_skipped = {},0,0,0,0
    verdict = 'no_counterexample_in_tested_range'
    with (out/'cases.jsonl').open('w') as log:
        try:
            for j in range(args.jmin,args.jmax+1):
                primary = generate_short(args.nmax,j)
                secondary = generate_block(args.nmax,j)
                if primary != secondary:
                    raise AssertionError('Independent coefficient recurrence disagreement')
                for n in range(args.nmax):
                    f,g = primary[n],primary[n+1]
                    matrix = bezout(g,f)
                    ok,pivots = positive_definite(matrix)
                    record = {'j':j,'n':n,'f':f,'g':g,'coefficient_crosscheck':True,
                              'strict_bezout_positive':ok,'leading_minors':list(map(str,pivots))}
                    if not ok:
                        fallback_count += 1
                        record['fallback'] = exact_fallback(f,g)
                        if not record['fallback']['interleaves']:
                            verdict = 'counterexample_candidate'
                    # Distinct algorithm on every row in the initial audited range,
                    # and boundary/sample rows beyond it. Strict Bezout is exact on ALL.
                    if n+1 <= args.sturm_n or n+1 == args.nmax or (n+1)%args.sturm_stride == 0:
                        if len(g)-1 <= args.sturm_max_degree:
                            record['g_sturm'] = sturm_real(g)
                            sturm_count += 1
                            if ok and not record['g_sturm']['all_real']:
                                raise AssertionError('Bezout/Sturm disagreement')
                        else:
                            record['g_sturm_skipped'] = {'reason':'redundant_crosscheck_degree_cap',
                                                         'degree':len(g)-1}
                            sturm_skipped += 1
                    record['elapsed_wall_seconds'] = time.monotonic()-start
                    record['cpu_seconds'] = time.process_time()-cpu_start
                    log.write(json.dumps(record,separators=(',',':'))+'\n')
                    log.flush()
                    completed[j] = n+1
                    cases += 1
                    if verdict == 'counterexample_candidate':
                        (out/'candidate.json').write_text(json.dumps(record,indent=2)+'\n')
                        raise StopIteration
                print(json.dumps({'j_complete':j,'nmax':args.nmax,'cases':cases,
                                  'wall':round(time.monotonic()-start,2)}),flush=True)
        except TimeoutError:
            verdict = 'budget_exhausted_no_counterexample_in_completed_cases'
        except StopIteration:
            pass
        except KeyboardInterrupt:
            verdict = 'interrupted_no_counterexample_in_completed_cases'
            raise
        except Exception as exc:
            verdict = 'error'
            manifest['error'] = repr(exc)
            raise
        finally:
            signal.alarm(0)
            manifest.update({'verdict':verdict,'completed_n_by_j':completed,'cases':cases,
                'fallback_cases':fallback_count,'independent_sturm_checks':sturm_count,
                'redundant_sturm_checks_skipped':sturm_skipped,
                'wall_seconds':time.monotonic()-start,'cpu_seconds':time.process_time()-cpu_start,
                'maxrss_platform_units':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                'cases_sha256':hashlib.sha256((out/'cases.jsonl').read_bytes()).hexdigest()})
            (out/'summary.json').write_text(json.dumps(manifest,indent=2)+'\n')
            print(json.dumps(manifest),flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('command',choices=['test','search'])
    parser.add_argument('--name',default='initial')
    parser.add_argument('--nmax',type=int,default=100)
    parser.add_argument('--jmin',type=int,default=4)
    parser.add_argument('--jmax',type=int,default=20)
    parser.add_argument('--seconds',type=int,default=1500)
    parser.add_argument('--sturm-n',type=int,default=40)
    parser.add_argument('--sturm-stride',type=int,default=20)
    parser.add_argument('--sturm-max-degree',type=int,default=25)
    args = parser.parse_args()
    if args.command == 'test':
        run_tests()
    else:
        search(args)
