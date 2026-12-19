# Gao–Gu Conjecture 4.12

**[The proposed repair starting at n ≥ 4 also fails](TAIL.md).** The indices 7, 8 and 2055 contradict the formula for every positive parameter congruent to 93 modulo 32768. [Exact verifier](verify_tail.py)

## Earlier counterexample at k = 2

Independent replay of the three circulated integers. For $k=2$ the weight of an up-step from height $h$ is $(2h+1)^4$. The sum of the products of up-step weights over Dyck paths of semilength $n$ is $L_n^{(2)}$. The conjecture asks for a 2-adic integer $\alpha$ and a nonnegative integer $c$ such that $d(n)=c+v_2(n-\alpha)$ for every $n\ge 2$, where $d(n)=v_2(L_n^{(2)}-C_n)-s_2(n)$ and $s_2(n)$ counts the ones in the binary expansion of $n$. [Gao and Gu, Conjecture 4.12](https://arxiv.org/pdf/1908.03914#page=26)

| $n$ | $v_2(L_n^{(2)}-C_n)$ | $s_2(n)$ | $d(n)$ |
| ---: | ---: | ---: | ---: |
| 2 | 4 | 1 | 3 |
| 3 | 13 | 2 | 11 |
| 19 | 11 | 3 | 8 |

Exactly one of $2-\alpha$ and $3-\alpha$ is odd, so the first two observations force $c=\min(3,11)=3$. At $n=3$ the conjecture then gives $v_2(3-\alpha)=8$, implying $\alpha\equiv 3$ modulo 32. At $n=19$ it gives $v_2(19-\alpha)=5$, implying $\alpha\equiv 19$ modulo 32. These residues are incompatible. The three exact observations refute the universal assertion.

## Reproduce the certificate

Run from the repository root.

```sh
python3 conjectures/gao-gu-4-12/replay.py
```

The script searches $k=1,2$ and $2\le n\le19$ by intersecting residue requirements. Its first conflict is at $k=2$ with $n=2,3,19$. It then computes each witness count both by path height after each step and by decomposition at the first return, then obtains the ordinary Catalan number by the binomial formula. It reproduces all three circulated integers exactly. A search can use the same height recurrence modulo a power of two and look for incompatible residue requirements as $n$ increases. A nonzero residue determines the exact valuation when it lies below the precision, while a zero residue gives a lower bound.

This is an exact Python replay with the residue argument above. The [original authors report a Lean proof for the earlier example](https://github.com/KenWuqianghao/kenwu-lab/tree/91d81a869ebcb23f3c53bd85183a44a3409fa428/results/morse-link-2adic-conjecture). The [workflow](../../catalog/COUNTEREXAMPLE_WORKFLOW.md) describes what a full Lean proof would need to connect.

## Check the small cases by enumeration

At semilength two, `UUDD` has up-steps from heights 0 and 1, so its
weight is $1^4 \cdot 3^4 = 81$. The two up-steps in `UDUD` both start at
height 0, giving weight $1$. The sum is $82$.

The test lists the paths directly for semilengths 0 through 8. It compares
the number of paths with the ordinary Catalan number and the weight sum
with both implementations used by the certificate.

```sh
python3 -m unittest discover -s conjectures/gao-gu-4-12 -p test_paths.py
```
