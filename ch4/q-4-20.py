def main():
    from sys import stdin
    from bisect import bisect_left
    e = stdin.readline
    
    n = int(e())
    x, y = map(int, e().split())
    l = sorted(list(list(map(int, e().split())) for _ in range(n)))
    
    p = i = 0; en = x
    while y > en:
        mx_en = -1
        while i < n and l[i][0] <= en:
            if l[i][1] > mx_en:
                mx_en = l[i][1]
            i += 1
        
        if mx_en <= en:
            print(-1)
            return
        en = mx_en; p += 1
    print(p)
main()
