def main():
    from sys import stdin
    from heapq import heappush, heappop, heapify
    e = stdin.readline
    
    n = int(e())
    l = list(map(int, e().split()))
    p = sorted(map(int, e().split()))
    
    heapify(l)
    win = 0
    for our in p:
        if our > l[0]:
           win += 1; heappop(l)
    
    print(win)
main()

