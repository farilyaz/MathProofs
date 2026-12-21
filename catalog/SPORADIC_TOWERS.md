# The fifteen sporadic Apéry-like sequences

[Home](../README.md) · [Proof guide](PROOF_GUIDE.md) · [Report a gap or earlier source](https://github.com/farilyaz/MathProofs/issues/new?template=research-feedback.yml)

**Proposed resolution under review.** Eight cases have arguments in
Roberto Blanco Gómez’s preprints. Seven further arguments are drafts in
this repository. Taken together they would establish the interpolation
conjecture for all fifteen sequences for every prime $p\ge7$. At $p=5$ the arguments cover fourteen cases.
For η the [exceptional prime draft](../conjectures/almkvist-eta/EXCEPTION.md)
rules out any analytic germ even on an infinite subsequence at five.
The earlier [nine-point test](../conjectures/almkvist-eta/FIVE.md) only
excludes a single series with integral coefficients.
The numerical checks do not establish this conclusion by themselves.

## What the conjecture asks

In the [original paper](https://doi.org/10.5281/zenodo.23935071), see
the conjecture following the numerical tests in the section on the other
nine sporadic sequences. For each sequence $u$, for all but finitely
many primes $p$, the aim is to find a character $\chi$ and, for each
positive integer $m$, two $p$-adic power series such that

$$
u(mp^r)=\Phi_m(p^r)+\chi(p)^r\Psi_m(p^r)\qquad(r\ge0).
$$

Both series must converge on a disc of radius greater than one with
bounds uniform in $m$. A single series means $\Psi_m=0$.
The radius and bound can depend on the prime and sequence. At a fixed
prime the minimum radius and maximum bound across fifteen cases suffice.

## Existing preprints by Blanco Gómez

| Cases | Where to check the argument |
| --- | --- |
| $A$ (Franel), $C$, $\alpha$ (Domb), $\gamma$ (Apéry), $\delta$, $\varepsilon$ | [Six-case theorem](https://aixiv.online/abs/2611.01460) with the [earlier three cases](https://aixiv.online/abs/2611.01461). |
| $E$ | [Balanced digits](https://aixiv.online/abs/2611.01459) and the [seven-case integral result](https://aixiv.online/abs/2611.01458). |
| $\zeta$ | [Two-variable Frobenius structure](https://aixiv.online/abs/2611.01457), Theorem A. In the [source package](https://doi.org/10.5281/zenodo.24089765), see the proof using the integral vector $\beta(m)$ and the fixed matrix $G^\natural(mz)$. These give uniform bounds since $|m|_p\le1$. The negative part vanishes for $p\equiv1\pmod6$, so the character modulo three works. |

## Seven local proof drafts

The character modulo three is positive at 1 and negative at 2.
The quadratic character modulo five is positive at 1 and 4 and negative
at 2 and 3. The prime column gives the range claimed in each draft.

| Case | Primes | Interpolation | Step to scrutinize |
| --- | --- | --- | --- |
| [Zagier B](../conjectures/zagier-b/README.md) | $p\ge5$ | Modulo three | Reflection of the fractional products in Section 4. |
| [Zagier D](../conjectures/apery-zeta-two/README.md) | $p\ge3$ | Single | Sum of the rational residues over all digits. |
| [Zagier F](../conjectures/zagier-f/README.md) | $p\ge5$ | Modulo three | Exterior determinant in Section 3 and comparison with C in Section 7. |
| [Cooper s₇](../conjectures/cooper-s7/README.md) | $p\ge5$ | Single | Boundary term at odd indices and divisibility at $y=-1$. |
| [Cooper s₁₀](../conjectures/fourth-powers/README.md) | $p\ge3$ | Single | Cancellation at all fractional parameters $j/4$. |
| [Cooper s₁₈](../conjectures/cooper-s18/README.md) | $p\ge5$ | Modulo three | Rank of the residue at $y=-1/4$ and the analytic inverse. |
| [Almkvist–Zudilin η](../conjectures/almkvist-eta/README.md) | $p\ge7$ | Modulo five | Two simultaneous intersections at $y=-2/3$ and the determinant in Section 4. |

The signed formulas allow a zero second series. The drafts give separate
arguments that a single series cannot suffice for $B(5^r)$, $F(5^r)$,
$s_{18}(11^r)$, $\eta(7^r)$ and $\eta(13^r)$. Those arguments use the
coefficient bounds as well as the finite calculations. For η there is
also an [explicit formula for the alternating cubic](../conjectures/almkvist-eta/README.md#5-detecting-the-alternating-term).

## Reproduce the finite checks

[GitHub Actions](https://github.com/farilyaz/MathProofs/actions/workflows/verify-sporadic.yml) runs the finite checks when a draft or its verification code changes.

From the repository root with [uv](https://github.com/astral-sh/uv) run

```sh
uv run --no-project --with sympy==1.14.0 python -B scripts/check_sporadic.py
```

With Python 3.10+ and SymPy already installed use
`python3 -B scripts/check_sporadic.py`. The [runner](../scripts/check_sporadic.py)
executes 13 scripts and stops on a failed check. The symbolic checks for
[s₁₈](../conjectures/cooper-s18/check_reduction.py) and
[η](../conjectures/almkvist-eta/check_reduction.py) retain the level
as an indeterminate. They verify the algebra used in the reduction.
The remaining steps include convergence, residue identities and
passage to infinite products. None of the seven proofs is Lean-certified.

For review, give the sequence, section, exact equation and the first
step you cannot justify. Include a theorem number and a link if you
know a prior resolution. The case list describes scope and attribution,
without a claim of priority.
