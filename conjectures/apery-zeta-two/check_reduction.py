"""Replay the combined-weight reduction in (Z/p^a Z)[y,k]."""

from math import comb, factorial
from verify import moments


def mul_k(f, coefficients, modulus):
    out = [0]*len(f)
    for i, x in enumerate(f):
        for j, y in enumerate(coefficients[:len(f)-i]):
            out[i+j] += x*y
    return [v % modulus for v in out]


def weights(p, precision):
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
            current = mul_k(current, [(2*j+1)*pow(z,j,work)
                                      for j in range(kmax+1)], work)
    base = [{} for _ in current]
    falling = [1]
    for d in range(degree+1):
        den = factorial(d)
        power = 1
        while den % p == 0:
            den //= p
            power *= p
        for j, v in enumerate(rows[0]):
            if v % power:
                raise ArithmeticError(('nonintegral', p, d, j))
            q = v//power * pow(den,-1,mod)
            for i, b in enumerate(falling):
                base[j][i] = (base[j].get(i,0)+b*q) % mod
        rows = [[(y-x) % work for x,y in zip(a,b)] for a,b in zip(rows,rows[1:])]
        falling = [x-d*y for x,y in zip([0]+falling,falling+[0])]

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
            for _ in range(2):
                f = linear(f, t-1, -p, p)
            f = linear(f, t, p, p)
            # Divide by (pk+t)^3. Increasing k degree carries a factor p.
            for _ in range(3):
                out = []
                for j in range(kmax+1):
                    prev = out[-1] if out else {}
                    col = f[j] if j < len(f) else {}
                    out.append({i: (col.get(i,0)-p*prev.get(i,0))*pow(t,-1,mod) % mod
                                for i in set(prev)|set(col)})
                f = out
        yield f, linear(f, t, 0, p)


def reduce_weight(f, mod):
    f = [dict(c) for c in f]
    obs = []
    for b in range(len(f)-1,1,-1):
        n = b-1
        g = f[b]
        q = {}
        carry = 0
        for i in range(max(g,default=0),0,-1):
            carry = (n*carry+g.get(i,0)) % mod
            q[i-1] = carry
        obs.append((g.get(0,0)+n*carry) % mod)
        # Subtract D_y(k^(b-2) q), omitting the two highest k powers.
        for i,c in q.items():
            if not c:
                continue
            def add(j, h, value):
                f[j][h] = (f[j].get(h,0)+value*c) % mod
            for l in range(b-3):
                add(l+3,i,-comb(b-2,l)*(-1)**(b-2-l))
            # (k-y)^2(k+y+1) has lower coefficients -y^2-2y, y^3+y^2.
            add(b-1,i+2,-1)
            add(b-1,i+1,-2)
            add(b-2,i+3,1)
            add(b-2,i+2,1)
    return f[:2], obs


def check(p, precision):
    mod = p**precision
    blocks = list(weights(p, precision))
    for i in range(2):
        combined = [{} for _ in range(2*precision+2)]
        for block in blocks:
            for j,col in enumerate(block[i]):
                for h,c in col.items():
                    combined[j][h] = (combined[j].get(h,0)+c) % mod
        (a,b), obs = reduce_weight(combined, mod)
        if any(obs):
            raise ArithmeticError((p,i,obs))
        if not any(any(reduce_weight(block[i],mod)[1]) for block in blocks):
            raise ArithmeticError(('missing individual obstruction', p, i))
        for n in range(1, 31):
            def ev(poly):
                return sum(c*n**h for h,c in poly.items())
            u,v = moments(n)
            if (ev(a)*u+ev(b)*n*v-moments(p*n)[i]*(p*n)**i) % mod:
                raise ArithmeticError((p,i,n))
    print(f'Both reductions and 60 raw moment identities passed modulo {p}^{precision}.')


if __name__ == '__main__':
    for prime in (3,5,7,11):
        check(prime, 10)
