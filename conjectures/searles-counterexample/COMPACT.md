# Smaller integer witnesses for Searles’ conjecture

The following two sets of weights realize distinct strict subset-sum orders on eight atoms.

| Weights | Flippable pairs | Facets |
| --- | ---: | ---: |
| (6, 12, 16, 24, 32, 67, 70, 134) | 35 | 35 |
| (6, 12, 16, 24, 32, 64, 67, 134) | 35 | 35 |

The first realizes the same order as the [original witness](README.md), whose largest weight is 804. The second gives a different chamber. The two CSV tables provide positive integer weights for all 35 flips in each order. The verifier checks them exactly using the same facet criterion as in the original proof.

## Minimality within each chamber

In a strict order realized by integer weights, each gap between adjacent subset sums is at least one. The [verifier](verify_compact.py) records eight adjacent comparisons in each order and checks a positive integer combination of their gaps. The coefficient vector of that combination is three times the eighth unit vector, and its multipliers sum to 402. Therefore three times the largest weight is at least 402.

Every gap used in this bound equals one at the displayed representative. The eight gap rows are independent in each case. Consequently, attaining 134 forces all eight gaps to equal one and uniquely fixes the integer weights. Separate positive combinations prove that each representative also minimizes the sum of the weights, which is 361 and 355, respectively. The second representative also has the [minimum total weight among all eight-weight integer counterexamples](MINIMUM.md#minimum-total-weight).

## Replay

Run this from the repository root with Python 3.10 or later:

```sh
python3 conjectures/searles-counterexample/verify_compact.py
```

The script verifies the adjacent pairs, all flips, both integer lower bounds, and the uniqueness claim for the largest weight. It uses the Python standard library.
