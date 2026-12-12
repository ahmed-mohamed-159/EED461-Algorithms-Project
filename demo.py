"""Run all assignment examples, verify outputs, or run a single task: python demo.py 8."""
import argparse
from collections import Counter, defaultdict, deque
from itertools import combinations
from algorithms import *


def matrix(n, edges):
    return [[i!=j and tuple(sorted((i,j))) in edges for j in range(n)] for i in range(n)]
def complete(n): return matrix(n,set(combinations(range(n),2)))
def bipartite(k): return matrix(2*k,{(i,j) for i in range(k) for j in range(k,2*k)})
def dense(n): return matrix(n,set(combinations(range(n),2))-{(0,1),(2,3)})
CASES={1:[(5,'HTHTH'),(4,'HTHT'),(4,'TTTH')],2:[(2,(0,0),(0,1)),(3,(0,0),(0,1)),(4,(0,0),(3,2))],3:[(1,),(3,),(5,)],4:[(4,[(0,0),(0,1),(1,0),(1,1)]),(5,[(0,0),(0,1),(0,2),(1,0),(1,2)]),(5,[(0,0),(1,0),(2,0),(3,0),(4,0)])],5:[(3,complete(3)),(6,bipartite(3)),(5,dense(5))],6:[(1,),(2,),(3,)],7:[(10,),(8,),(3,)],8:[(2,0,0),(2,2,1),(3,3,6)]}
FUNCS=[None,removeCoins,tileDominoes,turnOffSwitches,colorPoints,seatKnights,breakAllSquares,designWineTests,tileTromino]

def verify(t,args,out):
    n=args[0]
    if t==1:
        ok,seq=out; a=list(args[1]); assert ok==(a.count('H')%2==1 or n==0)
        if ok:
            for i in seq:
                assert a[i]=='H'; a[i]=None
                for j in (i-1,i+1):
                    if 0<=j<n and a[j] is not None: a[j]='H' if a[j]=='T' else 'T'
            assert all(x is None for x in a)
    elif t==2:
        ok,ds=out; assert ok==(n%2==0)
        if ok:
            seen=set(args[1:]); assert len(ds)==(n*n-2)//2
            for a,b in ds:
                assert sum(abs(x-y) for x,y in zip(a,b))==1
                for p in (a,b): assert p not in seen and all(0<=x<n for x in p); seen.add(p)
            assert len(seen)==n*n
    elif t==3:
        m,seq=out; a=[1]*n
        for i in seq:
            assert i==n-1 or (a[i+1] and not any(a[i+2:])); a[i]^=1
        assert not any(a) and m==len(seq)
        # Independent shortest-path check for small cases.
        start=(1<<n)-1; q=deque([(start,0)]); seen={start}
        while q:
            state,d=q.popleft()
            if not state: assert d==m; break
            for i in range(n):
                if i==0 or state&((1<<i)-1)==1<<(i-1):
                    nxt=state^(1<<i)
                    if nxt not in seen: seen.add(nxt); q.append((nxt,d+1))
    elif t==4:
        assert len(out)==n and set(out)<=set('BW')
        for axis in (0,1):
            counts=defaultdict(Counter)
            for p,c in zip(args[1],out): counts[p[axis]][c]+=1
            assert all(abs(x['B']-x['W'])<=1 for x in counts.values())
    elif t==5:
        assert sorted(out)==list(range(n)); assert all(args[1][a][b] for a,b in zip(out,out[1:]+out[:1]))
    elif t==6:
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
    elif t==7:
        ok,schedule,decoder=out
        if not ok: assert 7**n<1000; return
        signals=[[0]*n for _ in range(1001)]
        for i,days in schedule.items():
            for day,labels in days.items():
                assert day<=4
                for label in labels: assert signals[label][i]==0; signals[label][i]=day+1
        assert len(decoder)==1000 and all(decoder[tuple(signals[i])]==i for i in range(1,1001))
    elif t==8:
        size=2**n; board={}; assert len(out)==(size*size-1)//3
        for i,tile in enumerate(out):
            cells=tile['cells']; col=tile['color']; assert col in 'BGW' and len(set(cells))==3
            assert len({r for r,c in cells})==len({c for r,c in cells})==2
            assert max(r for r,c in cells)-min(r for r,c in cells)==max(c for r,c in cells)-min(c for r,c in cells)==1
            for p in cells: assert p not in board and all(0<=x<size for x in p); board[p]=(i,col)
        assert (args[1],args[2]) not in board and len(board)==size*size-1
        for (r,c),(i,color) in board.items():
            for p in ((r+1,c),(r,c+1)):
                if p in board and board[p][0]!=i: assert board[p][1]!=color

def show(t,args,out):
    if t==5: print(f'Input: n={args[0]}, friends rows: '+ ' / '.join(''.join(str(int(x)) for x in row) for row in args[1]))
    else: print('Input:',args)
    if t==2 and out[0]:
        print('Output: possible=True; dominoes:',len(out[1]))
        for i in range(0,len(out[1]),2): print(' ',out[1][i:i+2])
    elif t==6: print(f'Output: {len(out)} edges: {out}')
    elif t==7:
        ok,schedule,decoder=out; print(f'Output: possible={ok}; unique codes={len(decoder)}')
        if ok: print('  Code for label 1000:',next(k for k,v in decoder.items() if v==1000),'-> 1000')
    elif t==8:
        print(f'Output: {len(out)} tiles; tile IDs and colors:')
        board={p:f'{i:02}{tile["color"]}' for i,tile in enumerate(out) for p in tile['cells']}
        for r in range(2**args[0]): print('  '+' '.join(board.get((r,c),' XX') for c in range(2**args[0])))
    else: print('Output:',out)
    print('PASS: independent validity checks')

def run(t):
    print(f'TASK {t} | {FUNCS[t].__name__}')
    for i,args in enumerate(CASES[t],1):
        print(f'Case {i}')
        out=FUNCS[t](*args); verify(t,args,out); show(t,args,out)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('task',nargs='?',type=int,choices=range(1,9)); a=p.parse_args()
    for t in ([a.task] if a.task else range(1,9)): run(t)
