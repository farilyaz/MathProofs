"""Replay finite certificates for the eventual periods modulo powers of 3."""

from three_adic_stable import stable_differences, transient_cycle
from verify import path_counts


def scan_periods(max_precision):
    for r in range(1, max_precision + 1):
        modulus = 3**r
        period = 1 if r <= 2 else 2 * 3**(r - 3)
        start = 0 if r <= 2 else max(1, (r - 3) // 2)
        end = start + 2 * period
        counts = list(path_counts(end, modulus))
        if counts[start:end - period + 1] != counts[start + period:end + 1]:
            raise ArithmeticError(f"Expected period failed at precision {r}")
        if start and counts[start - 1] == counts[start - 1 + period]:
            raise ArithmeticError(f"Expected preperiod failed at precision {r}")
        block = counts[start:start + period]
        for factor in (2, 3):
            if period % factor == 0:
                candidate = period // factor
                if block == block[:candidate] * factor:
                    raise ArithmeticError(f"Expected minimal period failed at precision {r}")
        print(f"r={r}: observed period {period}, start {start}")


def main():
    table = stable_differences(bases=(0, 1), stride=2, terms=7, offset=0)
    expected = {0: [1846, 351, 2106, 1944, 1458, 0, 0],
                1: [730, 1782, 1296, 1701, 729, 0, 0]}
    if table != expected:
        raise ArithmeticError(f"Parity table differs: {table}")
    print("Stable forward differences modulo 2187:", table)
    print("Scaled transient residues modulo 27:", transient_cycle())
    counts = list(path_counts(163, 2187))
    if (counts[1], counts[163]) != (1, 730):
        raise ArithmeticError("Pure periodicity counterexample did not replay")
    print("Pure periodicity witness:", counts[1], counts[163], "modulo 2187")
    scan_periods(9)


if __name__ == "__main__":
    main()
