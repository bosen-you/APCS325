def main():
    from sys import stdin
    from bisect import insort
    e = stdin.readline
    
    n = int(e())
    l = sorted([-i for i in map(int, e().split())])
    
    total = 0
    for i in range(n-1):
        num = l.pop() + l.pop()
        total += num
        insort(l, num)
    
    print(-sum(l)); print(-total)
main()

