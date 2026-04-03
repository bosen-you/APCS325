def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = []
    for _ in range(n):
        st, en = map(int, e().split())
        l.append([st, 1])
        l.append([en, -1])
    
    l.sort()
    ans = thick = 0; last = -1
    for p, q in l:
        if thick:
            ans += p-last
        last = p; thick += q
    print(ans)
main()

