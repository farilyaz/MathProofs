"""Integer tests for towers of signed binomial powers."""

from math import comb


def moments(n, d):
    totals = [0]*(d-1)
    c = 1
    for k in range(n+1):
        term = (-1)**(d*k) * c**d
        for i in range(d-1):
            totals[i] += term
            term *= k
        c = c*(n-k)//(k+1)
    if n <= 40 and totals[0] != sum(((-1)**k*comb(n,k))**d for k in range(n+1)):
        raise ArithmeticError((n,d))
    return totals


def verify(p, d, m, last):
    columns = []
    for r in range(last+1):
        n = m*p**r
        col = []
        for i,v in enumerate(moments(n,d)):
            q,rem = divmod(v,n**i)
            if rem:
                raise ArithmeticError(('division',n,d,i))
            col.append(q)
        columns.append(col)
    total = 0
    for i,row in enumerate(zip(*columns)):
        for h in range(1,last+1):
            row = [b-a*p**(h-1) for a,b in zip(row,row[1:])]
            for start,v in enumerate(row):
                exp = h*start+h*(h-1)//2+(h+4*d-1)//(4*d)
                if v % p**exp:
                    raise ArithmeticError((p,d,m,i,h,start))
                total += 1
    return total


if __name__ == '__main__':
    count = sum(verify(p,d,m,last) for p,last in [(3,6),(5,4),(7,3),(11,3)]
                for d in (3,4,6,8) if d%p for m in (1,2))
    print(f'{count} finite differences verified.')
