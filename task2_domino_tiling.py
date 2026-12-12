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


CASES = [(2,(0,0),(0,1)),(3,(0,0),(0,1)),(4,(0,0),(3,2))]


def verify(args, out):
    n=args[0]
    ok,ds=out; assert ok==(n%2==0)
    if ok:
        seen=set(args[1:]); assert len(ds)==(n*n-2)//2
        for a,b in ds:
            assert sum(abs(x-y) for x,y in zip(a,b))==1
            for p in (a,b): assert p not in seen and all(0<=x<n for x in p); seen.add(p)
        assert len(seen)==n*n


def show(args, out):
    print('Input:',args)
    print('Output:',out)
    print('PASS: independent validity checks')


if __name__ == '__main__':
    for i,args in enumerate(CASES,1):
        print(f'Case {i}')
        out = tileDominoes(*args)
        verify(args, out)
        show(args, out)
