from collections import Counter, defaultdict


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


CASES = [(4,[(0,0),(0,1),(1,0),(1,1)]),(5,[(0,0),(0,1),(0,2),(1,0),(1,2)]),(5,[(0,0),(1,0),(2,0),(3,0),(4,0)])]


def verify(args, out):
    n=args[0]
    assert len(out)==n and set(out)<=set('BW')
    for axis in (0,1):
        counts=defaultdict(Counter)
        for p,c in zip(args[1],out): counts[p[axis]][c]+=1
        assert all(abs(x['B']-x['W'])<=1 for x in counts.values())


def show(args, out):
    print('Input:',args)
    print('Output:',out)
    print('PASS: independent validity checks')


if __name__ == '__main__':
    for i,args in enumerate(CASES,1):
        print(f'Case {i}')
        out = colorPoints(*args)
        verify(args, out)
        show(args, out)
