def main():
    from sys import stdin
    e = stdin.readline
    
    m, n, k = map(int, e().split())
    a = sorted(map(int, e().split()))
    b = sorted(map(int, e().split()))
    
    j = n-1; ans = 0
    for i in a:
        while j > 0 and b[j] > k-i:
            j -= 1
        if i+b[j] == k: ans += 1
    print(ans)
main()
