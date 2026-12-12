from collections import deque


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


CASES = [(1,),(3,),(5,)]


def verify(args, out):
    n=args[0]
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


def show(args, out):
    print('Input:',args)
    print('Output:',out)
    print('PASS: independent validity checks')


if __name__ == '__main__':
    for i,args in enumerate(CASES,1):
        print(f'Case {i}')
        out = turnOffSwitches(*args)
        verify(args, out)
        show(args, out)
