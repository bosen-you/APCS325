def main():
    from sys import stdin
    from bisect import bisect_left, insort
    e = stdin.readline
    
    n = int(e())
    l = sorted(list(list(map(int, e().split())) for _ in range(n)))

    point = []; dmn = 200000001
    for x, y in l:
        out = []
        idx = bisect_left(point, (y-dmn, ))

        while idx < len(point) and point[idx][0] <= y+dmn:
            if point[idx][1] <= x-dmn:
                out.append(idx)
            else:
                dmn = min(dmn, abs(x-point[idx][1]) + abs(y-point[idx][0]))
            idx += 1
        
        for q in out[::-1]: point.pop(q)
        insort(point, (y, x))
    
    print(dmn)
main()

