def main():
    from sys import stdin
    from heapq import heappush, heappop, heapify
    e = stdin.readline

    n, d = map(int, e().split())
    l = list(map(int, e().split()))

    staff = d//n+1
    while True:
        c = l[:staff]
        heapify(c)
        for i in range(staff, n):
            heappush(c, heappop(c)+l[i])

        if max(c) > d:
            staff += 1
        else:
            print(staff)
            return
main()
