def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    pa = [-1]+[0]*n; h = [0]*(n+1)

    for i in range(1, n+1):
        ch = map(int, e().split())
        _ = next(ch)
        for j in ch:
            pa[j] = i

     
    head = pa.index(0)
    print(head)
    for i in range(1, n+1):
        j = pa[i]; cnt = 1

        while j != 0:
            h[j] = max(h[j], cnt)
            cnt += 1
            j = pa[j]
    
    print(sum(h))
main()
