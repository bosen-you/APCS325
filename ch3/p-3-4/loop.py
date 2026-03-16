def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = list(map(int, e().split()))
    
    total = 0
    for i in range(n-1, 0, -1):
        idx = n; maxs = 0
        for j in range(i-1, 0, -1):
            if l[j] > maxs:
                idx = j; maxs = l[j]

        total += (i-idx) if idx != n else i+1
        print(total)
    print(total)
main()

