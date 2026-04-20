def main():
    from sys import stdin
    from operator import itemgetter
    e = stdin.readline
    
    n, m = map(int, e().split())
    l = sorted(list(list(map(int, e().split())) for _ in range(n)))
    p = sorted(map(int, e().split()))
    
    # l1, r1 for line and l2, r2 for point
    def dis(l1, r1, l2, r2):
        if l2 >= r2: return 0

        mid = (l2+r2)>>1
        idx, mx = max(((i, l[i][0]*p[mid]+l[i][1]) for i in range(l1, r1)), key=itemgetter(1))

        return mx + dis(l1, idx+1, l2, mid) + dis(idx, r1, mid+1, r2)

    print(dis(0, n, 0, m))
main()
