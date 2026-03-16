def main():
    from sys import stdin
    from bisect import bisect_left, insort
    e = stdin.readline

    k = int(e())
    m, n = map(int, e().split())
    l = [[i for i in map(int, e().split())] for _ in range(m)]

    ps = [0]; psum = 0
    best = float('-inf')
    for i in range(m):
        for j in range(n):
            psum += l[i][j]
            idx = bisect_left(ps, psum-k)
            if idx < len(ps):
                best = max(best, psum-ps[idx])
                if best == k:
                    print(best)
                    break

            insort(ps, psum)

    print(best)
main()
