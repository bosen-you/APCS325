def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    
    pa = [-1]+[0]*n; h = [0]*(n+1); deg = [0]*(n+1)
    for i in range(1, n+1):
        child = map(int, e().split())
        deg[i] = next(child)
        for ch in child:
            pa[ch] = i
    
    que = [i for i in range(1, n+1) if deg[i] == 0]
    total = head = 0
    while head < len(que):
        v = que[head]; head += 1
        total += h[v]
        p = pa[v]
        if p == 0: 
            print(v); print(total)
            return 0

        h[p] = max(h[p], h[v]+1)
        deg[p] -= 1
        if deg[p] == 0: que.append(p)
    
main()

