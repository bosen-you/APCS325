def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = []
    for i in range(n):
        m, s, t = map(int, e().split())
        l.append((s, m)); l.append((t, -m))
    
    l.sort(key=lambda x: (x[0], -x[1]))
    p = pmx = 0
    for _, peo in l:
        p += peo
        pmx = max(pmx, p)
    print(pmx)
main()
