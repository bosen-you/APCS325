def main():
    from sys import stdin
    from bisect import bisect_left, bisect_right
    e = stdin.readline

    n, p = map(int, e().split())
    l = sorted(zip(map(int, e().split()), map(int, e().split()))) + [(float("inf"), float("inf"))]
    
    mx = 0
    for x, y in l:
        le = bisect_left(l, (x-p, )); ri = bisect_right(l, (x+p, ))
        for i in range(le, ri):
            if abs(l[i][0] - x) <= p:
                mx = max(mx, abs(y-l[i][1]))
    
    print(mx)
main()
