def main():
    from sys import stdin
    e = stdin.readline
    
    n, p = map(int, e().split())
    l = list(map(int, e().split()))
    
    ans = 0
    for i in range(1, 1 << n):
        sums = 1
        for j in range(n):
            if i & (1 << j):
                sums = (sums*l[j])%p
        if sums == 1:
            ans += 1
    print(ans)
main()

