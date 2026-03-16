def main():
    from sys import stdin
    from collections import defaultdict
    e = stdin.readline
    
    n, p = map(int, e().split())
    l = list(map(int, e().split()))

    def subset(v, idx, prod, res):
        if idx == len(v):
            res[prod] += 1
            return 
        subset(v, idx+1, prod, res)
        subset(v, idx+1, prod*v[idx]%p, res)

    sa = defaultdict(int); sb = defaultdict(int)
    subset(l[:n//2], 0, 1, sa); subset(l[n//2:], 0, 1, sb)

    ans = 0
    for a in sa:
        ans += sa[a] * sb[pow(a, -1, p)]
    print(ans-1)
main()

