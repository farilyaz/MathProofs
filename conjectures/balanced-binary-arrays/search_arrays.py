"""Count balanced binary arrays exactly and independently replay a counterexample."""

import argparse
import json
from functools import cache
from itertools import combinations
from pathlib import Path
from subprocess import PIPE, Popen
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skew-schur-ehrhart'))
from search import real_root_count  # noqa: E402


REFERENCE = {
    2: [1, 6],
    3: [1, 54],
    4: [1, 204, 90],
    5: [1, 540, 2490],
    6: [1, 1170, 20610, 1860],
    7: [1, 2226, 102690, 106260],
    8: [1, 3864, 380100, 1543920, 44730],
}


def independent_coefficient(n, r, d, k):
    """Count backwards from a fixed diagonal using labelled masks and feasibility bounds."""
    masks = tuple(selection for size in range(r + 1) for selection in combinations(range(d), size))

    @cache
    def finish(rows, remaining):
        total = sum(remaining)
        if total == 0:
            return 1
        if rows == 0 or remaining[-1] > rows or total > r * rows:
            return 0
        ways = 0
        for selection in masks:
            if any(remaining[i] == 0 for i in selection):
                continue
            after = list(remaining)
            for i in selection:
                after[i] -= 1
            ways += finish(rows - 1, tuple(sorted(after)))
        return ways

    return finish(n, (k,) * d)


def certify_witness(n, r, d, row):
    if not (n >= 1 and 1 <= r <= d and len(row) == r * n // d + 1):
        raise ValueError('invalid parameters or coefficient count')
    replay = [independent_coefficient(n, r, d, k) for k in range(r * n // d + 1)]
    if replay != row:
        raise ValueError('independent coefficient replay disagrees with the search engine')
    roots = real_root_count(replay)
    if roots >= len(row) - 1:
        raise ValueError('the candidate has no deficit in its real-root count')
    return {'n': n, 'r': r, 'd': d, 'degree': len(row) - 1, 'real_roots': roots, 'coefficients': row}


def search(engine, r, d, limit, witness_path, *, verified_through=0, on_verified=None, max_states=None, prune=False):
    if witness_path.exists():
        raise FileExistsError(f'witness destination already exists: {witness_path}')
    checked = 0
    command = [str(engine.resolve()), str(r), str(d), str(limit)]
    if max_states is not None or prune:
        command.append(str(max_states or 0))
    if prune:
        command.append('--prune')
    with Popen(command, stdout=PIPE, text=True) as worker:
        try:
            for line in worker.stdout:
                record = json.loads(line)
                n, row = record['n'], record['coefficients']
                assert n == checked + 1 and len(row) == r * n // d + 1
                assert row[0] == 1 and all(c > 0 for c in row)
                if (r, d) == (2, 4) and n in REFERENCE:
                    assert row == REFERENCE[n]
                if n <= 5:
                    assert row == [independent_coefficient(n, r, d, k) for k in range(len(row))]
                if n <= verified_through:
                    checked = n
                    continue
                if real_root_count(row) < len(row) - 1:
                    witness = certify_witness(n, r, d, row)
                    with witness_path.open('x') as output:
                        json.dump(witness, output, indent=2)
                        output.write('\n')
                    print(f'Verified counterexample at n={n}. Witness saved to {witness_path}', flush=True)
                    return 'witness'
                checked = n
                if on_verified is not None:
                    on_verified(n, row, record['states'])
                if n == 1 or n % 5 == 0 or n == limit:
                    print(f'r={r} d={d} n={n}: {record["states"]} states, degree {len(row)-1}, all roots real',
                          flush=True)
            status = worker.wait()
            if status == 2 and max_states is not None:
                return 'state limit'
            if status != 0 or checked != limit:
                raise RuntimeError(f'counting engine stopped after {checked} completed rows')
        finally:
            if worker.poll() is None:
                worker.terminate()
    print(f'No counterexample in {checked} complete polynomials for r={r}, d={d}.', flush=True)
    return 'complete'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('row_limit', type=int, nargs='?')
    parser.add_argument('columns', type=int, nargs='?')
    parser.add_argument('max_rows', type=int, nargs='?')
    parser.add_argument('--engine', type=Path, help='path to the compiled counting engine')
    parser.add_argument('--witness', type=Path, default=Path('counterexample.json'))
    parser.add_argument('--prune', action='store_true', help='discard states that cannot balance by the requested horizon')
    parser.add_argument('--replay', type=Path, help='verify a saved witness without the C++ engine')
    args = parser.parse_args()
    if args.replay:
        certificate = json.loads(args.replay.read_text())
        verified = certify_witness(certificate['n'], certificate['r'], certificate['d'], certificate['coefficients'])
        if verified != certificate:
            raise ValueError('witness metadata disagrees with the replay')
        print('Counterexample independently verified.')
    else:
        if args.engine is None or None in (args.row_limit, args.columns, args.max_rows):
            parser.error('search requires ROW_LIMIT COLUMNS MAX_ROWS and --engine')
        search(args.engine, args.row_limit, args.columns, args.max_rows, args.witness, prune=args.prune)
