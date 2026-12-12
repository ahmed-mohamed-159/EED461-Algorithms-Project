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


CASES = [(2,0,0),(2,2,1),(3,3,6)]


def verify(args, out):
    n=args[0]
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


def show(args, out):
    print('Input:',args)
    print(f'Output: {len(out)} tiles; tile IDs and colors:')
    board={p:f'{i:02}{tile["color"]}' for i,tile in enumerate(out) for p in tile['cells']}
    for r in range(2**args[0]): print('  '+' '.join(board.get((r,c),' XX') for c in range(2**args[0])))
    print('PASS: independent validity checks')


if __name__ == '__main__':
    for i,args in enumerate(CASES,1):
        print(f'Case {i}')
        out = tileTromino(*args)
        verify(args, out)
        show(args, out)
