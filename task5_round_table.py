from functools import lru_cache
from itertools import combinations


def seatKnights(n, friends):
    """Subset dynamic programming for a Hamiltonian cycle rooted at 0."""
    if n <= 2 or len(friends)!=n or any(len(row)!=n for row in friends): raise ValueError('Invalid matrix')
    @lru_cache(None)
    def can(mask, last):
        if mask == (1<<n)-1: return bool(friends[last][0])
        return any(friends[last][v] and can(mask|(1<<v),v) for v in range(1,n) if not mask>>v&1)
    if not can(1,0): return []
    path=[0]; mask=1
    while len(path)<n:
        v=next(v for v in range(1,n) if not mask>>v&1 and friends[path[-1]][v] and can(mask|(1<<v),v))
        path.append(v); mask|=1<<v
    return path


def matrix(n, edges):
    return [[i!=j and tuple(sorted((i,j))) in edges for j in range(n)] for i in range(n)]
def complete(n): return matrix(n,set(combinations(range(n),2)))
def bipartite(k): return matrix(2*k,{(i,j) for i in range(k) for j in range(k,2*k)})
def dense(n): return matrix(n,set(combinations(range(n),2))-{(0,1),(2,3)})

CASES = [(3,complete(3)),(6,bipartite(3)),(5,dense(5))]


def verify(args, out):
    n=args[0]
    assert sorted(out)==list(range(n)); assert all(args[1][a][b] for a,b in zip(out,out[1:]+out[:1]))


def show(args, out):
    print('Input:',args)
    print('Output:',out)
    print('PASS: independent validity checks')


if __name__ == '__main__':
    for i,args in enumerate(CASES,1):
        print(f'Case {i}')
        out = seatKnights(*args)
        verify(args, out)
        show(args, out)
