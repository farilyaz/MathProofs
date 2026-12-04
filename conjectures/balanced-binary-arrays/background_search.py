"""Run resumable, low-resource rounds of the balanced-array counterexample search."""

import argparse
import fcntl
import json
import os
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

from search_arrays import search


# These four completed prefixes are recorded in the first-sweep notes.
BASELINE = {(2, 4): 90, (3, 5): 45, (3, 6): 32, (4, 5): 36}
FIRST_BLOCKS = {
    (2, 5): 46, (4, 6): 26, (5, 6): 24,
    (3, 7): 20, (4, 7): 19, (5, 7): 18, (6, 7): 17,
    (3, 8): 16, (4, 8): 15, (5, 8): 14, (6, 8): 13,
    (3, 9): 13, (4, 9): 12, (6, 9): 11,
    (3, 10): 11, (5, 10): 10, (8, 10): 9,
    (2, 4): 104, (3, 5): 52, (3, 6): 38, (4, 5): 44,
}


def weakest_ratio(row):
    degree = len(row) - 1
    return min((Fraction(j * (degree - j) * row[j]**2,
                         (j + 1) * (degree - j + 1) * row[j - 1] * row[j + 1])
                for j in range(1, degree)), default=None)


def save(path, state):
    state['updated_utc'] = datetime.now(timezone.utc).isoformat(timespec='seconds')
    pending = path.with_suffix('.tmp')
    pending.write_text(json.dumps(state, indent=2) + '\n')
    pending.replace(path)


def choose(families, max_states):
    candidates = []
    for order, (key, family) in enumerate(families.items()):
        r, d = map(int, key.split(','))
        rows = family['verified_rows']
        # Leave room for every column load in the engine's 64-bit key.
        maximum_rows = (1 << (64 // d)) - 1
        if family.get('pruned_cap', 0) >= max_states or rows >= maximum_rows:
            continue
        score = family.get('weakest_newton')
        candidates.append((family['rounds'], Fraction(*score) if score else Fraction(10), order, key, maximum_rows))
    return min(candidates) if candidates else None


def run(directory, engine, max_states, jobs):
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / 'worker.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        checkpoint = directory / 'checkpoint.json'
        witness = directory / 'counterexample.json'
        if witness.exists():
            print(f'Verified witness already saved at {witness}', flush=True)
            return

        state = json.loads(checkpoint.read_text()) if checkpoint.exists() else {
            'newly_verified': 0, 'completed_blocks': 0, 'families': {},
        }
        families = state['families']
        for r, d in FIRST_BLOCKS:
            baseline = BASELINE.get((r, d), 0)
            families.setdefault(f'{r},{d}', {
                'baseline_rows': baseline, 'verified_rows': baseline, 'rounds': 0,
            })
        state['max_states'] = max_states
        state['method'] = 'horizon pruning'
        state['worker_pid'] = os.getpid()
        remaining = jobs
        print(f"Starting at {state['newly_verified']} additional verified rows, budget {max_states} states",
              flush=True)

        while remaining is None or remaining > 0:
            selected = choose(families, max_states)
            if selected is None:
                state.update(status='limits reached', current=None)
                save(checkpoint, state)
                print('All configured families reached their limits. Checkpoint saved.', flush=True)
                return
            _, _, _, key, maximum_rows = selected
            r, d = map(int, key.split(','))
            family = families[key]
            start = family['verified_rows']
            span = 1 if family.get('short_block') else max(5, start // 9)
            limit = min(maximum_rows, start + span if family.get('short_block')
                        else max(FIRST_BLOCKS[r, d], start + span))
            state.update(status='running', current={'r': r, 'd': d, 'next_n': start + 1, 'target_n': limit})
            save(checkpoint, state)
            print(f'r={r} d={d}: checking n={start + 1}..{limit}', flush=True)

            def record(n, row, states):
                family['verified_rows'] = n
                family['last_frontier_states'] = states
                ratio = weakest_ratio(row)
                best = family.get('weakest_newton')
                if ratio is not None and (best is None or ratio < Fraction(*best)):
                    family['weakest_newton'] = [ratio.numerator, ratio.denominator]
                    family['weakest_at_n'] = n
                state['newly_verified'] += 1
                state['current']['next_n'] = n + 1
                save(checkpoint, state)

            outcome = search(engine, r, d, limit, witness, verified_through=start,
                             on_verified=record, max_states=max_states, prune=True)
            family['rounds'] += 1
            state['completed_blocks'] += 1
            if outcome == 'witness':
                state.update(status='verified counterexample', current=None)
                save(checkpoint, state)
                return
            if outcome == 'state limit':
                if limit > family['verified_rows'] + 1:
                    family['short_block'] = True
                    print(f'r={r} d={d}: retrying with a one-row horizon next round', flush=True)
                else:
                    family['pruned_cap'] = max_states
                    print(f"r={r} d={d}: capped after n={family['verified_rows']}", flush=True)
            if remaining is not None:
                remaining -= 1
        state.update(status='requested block count reached', current=None)
        save(checkpoint, state)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path, required=True)
    parser.add_argument('--engine', type=Path, required=True)
    parser.add_argument('--max-states', type=int, default=1_800_000)
    parser.add_argument('--jobs', type=int, help='number of blocks to run before saving and exiting')
    args = parser.parse_args()
    if args.max_states < 1 or (args.jobs is not None and args.jobs < 1):
        parser.error('limits must be positive')
    run(args.directory, args.engine, args.max_states, args.jobs)
