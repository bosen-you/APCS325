def main():
    from sys import stdin
    from bisect import bisect_left
    e = stdin.readline

    n = int(e())
    l = zip(map(int, e().split()), map(int, e().split()))
    stk = [(float("-inf"), -1)]; total = 0
    
    for i, (v, x) in enumerate(l):
        idx = bisect_left(stk, (-x-v,))-1
        total += i-stk[idx][1]-1

        while stk[-1][0] >= -v:
            stk.pop()
        stk.append((-v, i))
    print(total)
main()

