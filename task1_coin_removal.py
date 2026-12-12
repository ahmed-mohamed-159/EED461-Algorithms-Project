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


CASES = [(5,'HTHTH'),(4,'HTHT'),(4,'TTTH')]


def verify(args, out):
    n=args[0]
    ok,seq=out; a=list(args[1]); assert ok==(a.count('H')%2==1 or n==0)
    if ok:
        for i in seq:
            assert a[i]=='H'; a[i]=None
            for j in (i-1,i+1):
                if 0<=j<n and a[j] is not None: a[j]='H' if a[j]=='T' else 'T'
        assert all(x is None for x in a)


def show(args, out):
    print('Input:',args)
    print('Output:',out)
    print('PASS: independent validity checks')


if __name__ == '__main__':
    for i,args in enumerate(CASES,1):
        print(f'Case {i}')
        out = removeCoins(*args)
        verify(args, out)
        show(args, out)

