# Counterexamples to the 5-adic Morse link valuation conjecture

**Result.** Gao and Gu's Conjecture 4.13, their corrected formulation of a conjecture of Postnikov, fails at $n=785$. It predicts $v_5(L_{785})=8$, while the exact value is $9$. More generally, every $n=785+156250t$ with integer $t\ge0$ is a counterexample. [Gao and Gu, Conjecture 4.13](https://arxiv.org/pdf/1908.03914#page=26)

## Statement and arithmetic of the witness

Let $L_n$ be the sum of the weights of Dyck paths of semilength $n$. Each rise from height $h$ contributes $b(h)=(2h+1)^2$ to the product for its path. Write $v_5(a)$ for the exponent of $5$ in a nonzero number $a$. The conjecture asserts $v_5(L_n)=2$ for even $n\ge4$ and $v_5(L_n)=3+v_5(n-\alpha)$ for odd $n\ge5$. Here $\alpha$ has 5-adic expansion $\ldots111120$ in base 5. In $\mathbb Z_5$ this is $10+\sum_{i\ge2} 5^i = 10-25/4 = 15/4$. Hence $v_5(n-\alpha)=v_5(4n-15)$. At $n=785$, $4n-15=3125=5^5$ and the conjecture predicts $8$. [Gao and Gu, Definition 1.1 and Conjecture 4.13](https://arxiv.org/pdf/1908.03914)

## Proof by a finite matrix certificate

Work modulo $M=5^{10}=9{,}765{,}625$. A path reaching height 18 has an up-step from each of heights $2,7,12,17$. Their weights are $5^2,15^2,25^2,35^2$, whose product is divisible by $M$. Such paths contribute zero modulo $M$, so we can restrict to heights $0,\dots,17$.

For $i=0,\dots,8$ the $i$th entry of the state vector $s_n$ counts the weighted prefixes of length $2n$ ending at height $h=2i$, modulo $M$. With $s_0=(1,0,\ldots,0)^\mathsf{T}$, two more steps give $s_{n+1}=A s_n$, where the nonzero entries in column $i$ are

- $A_{i,i}=b(2i)+b(2i-1)$ for $i\ge1$ and $A_{0,0}=b(0)$, from an up-down or down-up pair
- $A_{i-1,i}=1$ for $i\ge1$, from two down-steps
- $A_{i+1,i}=b(2i)b(2i+1)$ for $i\le7$, from two up-steps

The zeroth entry of $s_n$ is $L_n$ modulo $M$. Binary matrix exponentiation gives the following two exact congruences.

~~~text
s_785 = (7812500, 1664775, 6001500, 8197275, 5761875,
         8377500, 4968750, 1953125, 0)^T   (mod 9765625)
A^156250 s_785 = s_785                     (mod 9765625)
~~~

The first congruence gives $L_{785}\equiv 4\cdot5^9\pmod{5^{10}}$. The second gives $s_{785+156250t}=s_{785}$ for all $t\ge0$ by induction. Each index in the progression is odd, and $4(785+156250t)-15\equiv 5^5\pmod{5^6}$. Therefore every index in the progression has actual valuation $9$ and predicted valuation $8$.

## Reproduction and scope

Run from the repository root.

~~~sh
python3 conjectures/morse-link-valuations/verify.py --scan-three-adic
~~~

The script checks the two matrix congruences with exact integers. A step-by-step weighted-path calculation and an independent coefficient extraction from the finite continued fraction agree at every index through 785. For the latter, $F_{17}(x)=1$ and $F_h(x)=(1-b(h)xF_{h+1}(x))^{-1}$, by splitting an excursion into successive first returns. The coefficient of $x^n$ in $F_0$ counts the restricted paths. The first failure in the checked range $4\le n\le785$ occurs at 785. The calculations were replayed in Python. A Lean formalization has not been run.

Postnikov’s manuscript singled out 785 as a predicted record index and reported checks through 300. The public `vidvudsc/maths` repository gives the same witness and progression, along with a Lean formalization. The [priority audit](PRIOR_ART.md) records the private and public GitHub timestamps. [Postnikov, §4](https://math.mit.edu/~apost/papers/morse-brief.pdf#page=7) · [Public proof and certificate](https://github.com/vidvudsc/maths/tree/2a48bf166d34b71f8991eedb55eaa80cb961900e/gao-gu-conjecture-4-13)

## Related open target · Conjecture 4.14

For odd $n\ge3$, the conjecture says that $v_3(L_n-1)$ depends only on $v_3(n-\alpha)$ and its first nonzero ternary digit, for some $\alpha\in\mathbb Z_3$. At a node of the ternary residue tree containing $\alpha$, the two child classes away from $\alpha$ must each have constant $v_3(L_n-1)$. So two varying children at any forced node would give a finite disproof. [Gao and Gu, Conjecture 4.14](https://arxiv.org/pdf/1908.03914#page=26)

The optional scan found no contradiction for the 99,999 odd indices from 3 through 199,999 at modulus $3^{24}$. It forces $\alpha\equiv7892\pmod{19683}$ from those data. Inside that forced class all observed children modulo $59049$ have constant valuations. This records a finite constraint on $\alpha$.

The follow-up forced 96 ternary digits and proved a valuation formula for the stable interpolation. [3-adic search and proof](THREE_ADIC.md)
