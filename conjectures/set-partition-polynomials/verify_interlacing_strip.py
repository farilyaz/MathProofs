"""Check oriented consecutive interlacing in a finite low-degree strip."""

import hashlib
import json
import os
from pathlib import Path
from time import monotonic, process_time

from research import bezout, generate_block, generate_short, positive_definite


def main():
    cpus = os.cpu_count() or 0
    if cpus < 6:
        raise RuntimeError('At least six visible CPUs are needed for the one-worker budget')
    os.nice(19)
    start, cpu_start = monotonic(), process_time()
    coverage = []
    for j in range(4, 101):
        rows = generate_short(4*j, j)
        if rows != generate_block(4*j, j):
            raise ArithmeticError(f'Coefficient recurrences disagree for j={j}')
        minimum_minor = None
        for n, (earlier, later) in enumerate(zip(rows, rows[1:])):
            passed, minors = positive_definite(bezout(later, earlier))
            if not passed:
                raise ArithmeticError(f'Strict certificate failed for j={j}, n={n}')
            if minors:
                smallest = min(minors)
                minimum_minor = smallest if minimum_minor is None else min(minimum_minor, smallest)
        coverage.append({'j': j, 'last_later_index': 4*j, 'minimum_nonempty_minor': minimum_minor})

    result = {
        'status': 'passed',
        'pairs': sum(row['last_later_index'] for row in coverage),
        'coverage': coverage,
        'source_hashes': {name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                          for name in ('verify_interlacing_strip.py', 'research.py')},
        'logical_cpus': cpus,
        'workers': 1,
        'wall_seconds': monotonic()-start,
        'cpu_seconds': process_time()-cpu_start,
    }
    output = Path(__file__).with_name('results')/'interlacing_strip.json'
    output.write_text(json.dumps(result, indent=2)+'\n')
    print({key: value for key, value in result.items() if key != 'coverage'})


if __name__ == '__main__':
    main()
