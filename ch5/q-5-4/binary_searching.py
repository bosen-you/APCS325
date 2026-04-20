def main():
    from sys import stdin
    from bisect import bisect_left
    e = stdin.readline
    
    def inv(le, ri):
        if le+1 >= ri: return 0
        
        m = (le+ri)>>1
        w = inv(le, m) + inv(m, ri)

        right = sorted(l[m: ri])
        for v in l[le: m]:
            w += bisect_left(right, v)
        return w

    n = int(e())
    l = list(map(int, e().split()))
    print(inv(0, n))
main()
