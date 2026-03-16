def main():
    from sys import stdin
    from bisect import bisect_left
    e = stdin.readline
    
    m, n, k = map(int, e().split())
    a = sorted(map(int, e().split()))
    
    ans = 0
    for i in map(int, e().split()):
        idx = bisect_left(a, k-i)
        if idx < len(a) and i + a[idx] == k:
            ans += a.count(a[idx])
    
    print(ans)
main()

