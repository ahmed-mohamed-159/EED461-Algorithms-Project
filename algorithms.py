"""EED461: Eight algorithmic techniques. All position indices are zero-based."""
from collections import defaultdict
from functools import lru_cache


def removeCoins(n, coins):
    """Greedy: remove the leftmost head, then clear its preceding tails."""
    a = list(coins)
    if n != len(a) or any(c not in 'HT' for c in a):
        raise ValueError('Expected n coins, each H or T')
    if n == 0:
        return True, []
    if a.count('H') % 2 == 0:
        return False, []
    order = []
    def remove(i):
        assert a[i] == 'H'
        a[i] = None
        order.append(i)
        for j in (i-1, i+1):
            if 0 <= j < n and a[j] is not None:
                a[j] = 'T' if a[j] == 'H' else 'H'
    start = 0
    for i in range(n):
        if a[i] == 'H':
            remove(i)
            for j in range(i-1, start-1, -1):
                remove(j)
            start = i+1
    assert start == n
    return True, order


def tileDominoes(n, missing1, missing2):
    """Brute force with backtracking; each domino is a pair of cells."""
    a, b = tuple(missing1), tuple(missing2)
    if not 2 <= n <= 8 or a == b or any(not 0 <= k < n for p in (a,b) for k in p) or (sum(a)-sum(b))%2 == 0:
        raise ValueError('Expected 2..8 and two distinct opposite-color holes')
    if n*n % 2:
        return False, []
    occupied = set((a,b)); result = []
    def search():
        cell = next(((r,c) for r in range(n) for c in range(n) if (r,c) not in occupied), None)
        if cell is None:
            return True
        r,c = cell
        for other in ((r,c+1),(r+1,c)):
            if other[0]<n and other[1]<n and other not in occupied:
                occupied.update((cell,other)); result.append((cell,other))
                if search(): return True
                result.pop(); occupied.remove(cell); occupied.remove(other)
        return False
    return (True,result) if search() else (False,[])


def turnOffSwitches(n):
    """Decrease and conquer; first-only to zero traverses a reflected path."""
    if n < 0: raise ValueError('n must be nonnegative')
    moves = []
    def first_to_zero(start, k):
        # The reflected traversal is symmetric, so its reverse is identical.
        if k == 0: return
        first_to_zero(start+1,k-1)
        moves.append(start)
        first_to_zero(start+1,k-1)
    def all_to_zero(start,k):
        if k == 0: return
        if k == 1: moves.append(start); return
        all_to_zero(start+2,k-2)
        moves.append(start)
        first_to_zero(start+1,k-1)
    all_to_zero(0,n)
    return len(moves), moves


def colorPoints(n, points):
    """Iterative improvement: eliminate monochromatic pairs, monotonically."""
    points = [tuple(p) for p in points]
    if n != len(points) or len(set(points)) != n: raise ValueError('Expected n distinct points')
    groups = [defaultdict(list), defaultdict(list)]
    for i,(x,y) in enumerate(points):
        groups[0][x].append(i); groups[1][y].append(i)
    adj = [[] for _ in points]
    for group in groups:
        for ids in group.values():
            for a,b in zip(ids[::2],ids[1::2]):
                adj[a].append(b); adj[b].append(a)
    # Pair graph is bipartite: degree <=2, cycles alternate x and y edges.
    colors = ['B']*n; parity = [-1]*n
    for i in range(n):
        if parity[i] != -1: continue
        parity[i]=0; stack=[i]; improve=[]
        while stack:
            u=stack.pop()
            if parity[u]: improve.append(u)
            for v in adj[u]:
                if parity[v] == -1:
                    parity[v]=1-parity[u]; stack.append(v)
                else: assert parity[v] != parity[u]
        # All candidates are independent: every flip removes violations only.
        for u in improve:
            colors[u]='W'
    return colors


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


def designWineTests(testers):
    """Abstract coding puzzle: recursively partition 1000 labels.
    Symbol 0 means no signal; symbol d > 0 means a signal at day 29+d.
    This is a mathematical schedule, not a real-world experiment.
    """
    if testers<0: raise ValueError('testers must be nonnegative')
    base = 2 if testers >= 10 else (3 if testers >= 7 else 6)
    if base**testers<1000: return False, {}, {}
    schedule={i:{d:[] for d in range(base-1)} for i in range(testers)}; decoder={}
    def split(labels, level, prefix):
        if not labels: return
        if level==testers:
            assert len(labels)==1
            decoder[tuple(prefix)]=labels[0]; return
        capacity=base**(testers-level-1)
        for digit in range(base):
            part=labels[digit*capacity:(digit+1)*capacity]
            if digit: schedule[level][digit-1].extend(part)
            prefix.append(digit)
            split(part,level+1,prefix)
            prefix.pop()
    split(list(range(1,1001)),0,[])
    return True,schedule,decoder


def tileTromino(n, missingRow, missingCol):
    """Divide-and-conquer with fixed alternating boundary colors in 4x4 blocks."""
    if n<2 or not (0<=missingRow<2**n and 0<=missingCol<2**n): raise ValueError('Invalid board or hole')
    tiles=[]
    def rec(r,c,size,hole):
        h=size//2
        centers=[(r+h-1,c+h-1),(r+h-1,c+h),(r+h,c+h-1),(r+h,c+h)]
        q=2*(hole[0]>=r+h)+(hole[1]>=c+h)
        tiles.append({'cells':tuple(p for i,p in enumerate(centers) if i!=q),'color':'G'})
        for i in range(4):
            rr=r+(i//2)*h; cc=c+(i%2)*h
            miss=hole if i==q else centers[i]
            if h==2:
                cells=tuple((a,b) for a in range(rr,rr+2) for b in range(cc,cc+2) if (a,b)!=miss)
                tiles.append({'cells':cells,'color':'B' if i in (0,3) else 'W'})
            else: rec(rr,cc,h,miss)
    rec(0,0,2**n,(missingRow,missingCol))
    return tiles
