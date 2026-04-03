def main():
    from sys import stdin
    from bisect import bisect_left
    from heapq import heapreplace
    e = stdin.readline
    
    def check(x):
        q = [0]*x
        for i in l:
            heapreplace(q, i+q[0])
        return max(q) <= d

    n, d = map(int, e().split())
    l = tuple(map(int, e().split()))
    print(bisect_left(range(n), True, lo=1, key=check))
main()

