from functools import lru_cache
from itertools import combinations


def square_data(n):
    """Encode H(r,c) as (2r,c), V(r,c) as (2r+1,c)."""
    edges=[(2*r,c) for r in range(n+1) for c in range(n)] + [(2*r+1,c) for r in range(n) for c in range(n+1)]
    index={e:i for i,e in enumerate(edges)}; squares=[]
    for k in range(1,n+1):
        for r in range(n-k+1):
            for c in range(n-k+1):
                boundary=[(2*r,c+j) for j in range(k)]+[(2*(r+k),c+j) for j in range(k)]+[(2*(r+j)+1,c) for j in range(k)]+[(2*(r+j)+1,c+k) for j in range(k)]
                squares.append(tuple(index[e] for e in boundary))
    return edges,squares


def breakAllSquares(n):
    """Memoized minimum hitting-set DP over intact-square bit masks."""
    if n<0: raise ValueError('n must be nonnegative')
    edges,squares=square_data(n); covers=[0]*len(edges)
    for i,s in enumerate(squares):
        for e in s: covers[e]|=1<<i
    choice={}
    @lru_cache(None)
    def dp(mask):
        if not mask: return 0
        i=(mask&-mask).bit_length()-1
        candidates=squares[i]
        best=min((1+dp(mask & ~covers[e]),e) for e in candidates)
        choice[mask]=best[1]
        return best[0]
    mask=(1<<len(squares))-1; dp(mask); out=[]
    while mask:
        e=choice[mask]; out.append(edges[e]); mask &= ~covers[e]
    return out


CASES = [(1,),(2,),(3,)]


def verify(args, out):
    n=args[0]
    edges,sq=square_data(n); selected={edges.index(e) for e in out}
    assert len(selected)==len(out) and all(selected.intersection(s) for s in sq)
    # Exhaustive independent minimality check for small example boards.
    if n<=3:
        cov=[sum(1<<i for i,s in enumerate(sq) if e in s) for e in range(len(edges))]; full=(1<<len(sq))-1
        for k in range(len(out)):
            for group in combinations(cov,k):
                mask=0
                for x in group: mask|=x
                assert mask!=full


def show(args, out):
    print('Input:',args)
    print(f'Output: {len(out)} edges: {out}')
    print('PASS: independent validity checks')


if __name__ == '__main__':
    for i,args in enumerate(CASES,1):
        print(f'Case {i}')
        out = breakAllSquares(*args)
        verify(args, out)
        show(args, out)
