def main():
    from sys import stdin
    from bisect import bisect_left, bisect_right
    e = stdin.readline
    
    n, p = map(int, e().split())
    l = list(map(int, e().split()))

    def subset(v):
        prod = []
        for e in v:
            prod += [e*i%p for i in prod] + [e]
        return prod
    
    def count(arr, x):
        return bisect_right(arr, x) - bisect_left(arr, x)

    sa = subset(l[:n//2])
    sb = sorted(subset(l[n//2:]))
    
    ans = count(sb, 1)
    for a in sa:
        if a == 1: ans += 1
        ans += count(sb, pow(a, -1, p))
    
    print(ans)
main()

