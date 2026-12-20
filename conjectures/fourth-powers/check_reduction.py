"""Replay the combined-weight reduction in (Z/p^a Z)[y,k]."""

from math import comb, factorial
from verify import moments


def mul_k(f, coefficients, modulus):
    out = [0]*len(f)
    for i, x in enumerate(f):
        for j, y in enumerate(coefficients[:len(f)-i]):
            out[i+j] += x*y
    return [v % modulus for v in out]


def weights(p, precision, d):
    mod = p**precision
    # Section 1 gives valuation at least half the maximum of the two
    # degrees after exponentiation. Keep twice the required y range.
    degree = 4*precision
    kmax = 2*precision
    # Interpolate in y by forward differences. Reserve enough precision
    # to divide by degree! before reducing the coefficients modulo mod.
    work = mod * p**degree
    rows = []
    current = [1]+[0]*kmax
    for n in range(degree+1):
        rows.append(current)
        for i in range(p*n+1, p*(n+1)):
            z = p*pow(i, -1, work)
            current = mul_k(current, [comb(d+j-1,j)*pow(z,j,work)
                                      for j in range(kmax+1)], work)
    base = [{} for _ in current]
    falling = [1]
    for order in range(degree+1):
        den = factorial(order)
        power = 1
        while den % p == 0:
            den //= p
            power *= p
        for j, v in enumerate(rows[0]):
            if v % power:
                raise ArithmeticError(('nonintegral', p, order, j))
            q = v//power * pow(den,-1,mod)
            for i, b in enumerate(falling):
                base[j][i] = (base[j].get(i,0)+b*q) % mod
        rows = [[(y-x) % work for x,y in zip(a,b)] for a,b in zip(rows,rows[1:])]
        falling = [x-order*y for x,y in zip([0]+falling,falling+[0])]

    def linear(f, const, y, k):
        result = [{} for _ in range(len(f)+1)]
        for j, col in enumerate(f):
            for i, a in col.items():
                for h, l, c in [(i,j,const),(i+1,j,y),(i,j+1,k)]:
                    result[l][h] = (result[l].get(h,0)+a*c) % mod
        return result

    f = base
    for t in range(p):
        if t:
            for _ in range(d):
                f = linear(f, t-1, -p, p)
            # Divide by (pk+t)^d. Increasing k degree carries a factor p.
            for _ in range(d):
                out = []
                for j in range(kmax+1):
                    prev = out[-1] if out else {}
                    col = f[j] if j < len(f) else {}
                    out.append({i: (col.get(i,0)-p*prev.get(i,0))*pow(t,-1,mod) % mod
                                for i in set(prev)|set(col)})
                f = out
        powers = [f]
        for _ in range(d-2):
            powers.append(linear(powers[-1], t, 0, p))
        yield powers


def reduce_weight(f, mod, d):
    f = [dict(c) for c in f]
    obs = {}
    inv = pow(d, -1, mod)
    for b in range(len(f)-1,d-2,-1):
        j = b-d+1
        root = j*inv % mod
        g = f[b]
        q = {}
        carry = 0
        for i in range(max(g,default=0),0,-1):
            carry = (root*carry+g.get(i,0)) % mod
            q[i-1] = carry*inv % mod
        obs[j] = (g.get(0,0)+root*carry) % mod
        # Remove k^d(k-1)^j - (k-y)^d k^j times q below the pivot.
        for i,c in q.items():
            if not c:
                continue
            for l in range(2,j+1):
                col = f[b+1-l]
                col[i] = (col.get(i,0)-c*comb(j,l)*(-1)**l) % mod
            for l in range(2,d+1):
                col = f[b+1-l]
                col[i+l] = (col.get(i+l,0)+c*comb(d,l)*(-1)**l) % mod
    return f[:d-1], obs


def check(p, precision, d):
    mod = p**precision
    blocks = list(weights(p, precision, d))
    fractions = set()
    for i in range(d-1):
        combined = [{} for _ in range(2*precision+d)]
        for block in blocks:
            for j,col in enumerate(block[i]):
                for h,c in col.items():
                    combined[j][h] = (combined[j].get(h,0)+c) % mod
            _, obs = reduce_weight(block[i], mod, d)
            fractions.update(j for j, value in obs.items() if j % d and value)
        coeffs, obs = reduce_weight(combined, mod, d)
        if any(obs.values()):
            raise ArithmeticError((p,d,i,obs))
        for n in range(1, 21):
            def ev(poly):
                return sum(c*n**h for h,c in poly.items())
            raw = moments(n,d)
            if (sum(ev(col)*raw[l] for l,col in enumerate(coeffs))
                    - moments(p*n,d)[i]) % mod:
                raise ArithmeticError((p,d,i,n))
    print(f'p={p}, d={d}, nontrivial fractional pivots {sorted(fractions)}, all canceled')
    return 20*(d-1)


if __name__ == '__main__':
    counts = sum(check(p, 12, d) for p in (3,5,7,11) for d in (3,4,6,8) if d%p)
    print(f'{counts} moment identities checked.')
