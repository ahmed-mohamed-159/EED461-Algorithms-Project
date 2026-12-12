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


CASES = [(10,),(8,),(3,)]


def verify(args, out):
    n=args[0]
    ok,schedule,decoder=out
    if not ok: assert 7**n<1000; return
    signals=[[0]*n for _ in range(1001)]
    for i,days in schedule.items():
        for day,labels in days.items():
            assert day<=4
            for label in labels: assert signals[label][i]==0; signals[label][i]=day+1
    assert len(decoder)==1000 and all(decoder[tuple(signals[i])]==i for i in range(1,1001))


def show(args, out):
    print('Input:',args)
    ok,schedule,decoder=out
    print(f'Output: possible={ok}; unique codes={len(decoder)}')
    if ok: print('  Code for label 1000:',next(k for k,v in decoder.items() if v==1000),'-> 1000')
    print('PASS: independent validity checks')


if __name__ == '__main__':
    for i,args in enumerate(CASES,1):
        print(f'Case {i}')
        out = designWineTests(*args)
        verify(args, out)
        show(args, out)
