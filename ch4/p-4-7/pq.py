def main():
    from sys import stdin
    from heapq import heappush, heappop, heapify
    e = stdin.readline
    
    n = int(e())
    l = list(map(int, e().split()))
    heapify(l)
    
    sums = 0
    for _ in range(n-1):
        num = heappop(l) + heappop(l)
        sums += num
        heappush(l, num)
    
    print(l[0]); print(sums)
main()
