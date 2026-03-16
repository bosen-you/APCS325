def main():
    from sys import stdin
    from heapq import heappush, heappop, heapify
    e = stdin.readline
    
    n, m = map(int, e().split())
    l = list(map(int, e().split()))
    c = l[:m]
    heapify(c)

    for i in range(m, n):
        heappush(c, heappop(c)+l[i])
    print(max(c))
main()

