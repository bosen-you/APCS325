def main():
    from sys import stdin
    from bisect import bisect_left
    e = stdin.readline
    
    def subset(v):
        prod = []
        for i in v:
            prod += [i+q for q in prod] + [i]
        return prod

    n, p = map(int, e().split())
    l = list(map(int, e().split()))

    mins = 0
    sa = subset(l[n//2:]); sb = sorted(subset(l[:n//2]))
    for a in sa:
        if p > a > mins: mins = a
        idx = bisect_left(sb, p-a)-1
        if p > a+sb[idx] > mins: mins = a+sb[idx]
        
    print(mins)
main()

