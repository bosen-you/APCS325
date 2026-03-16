def main():
    from sys import stdin
    e = stdin.readline
    
    n, m, k = map(int, e().split())
    a = set(map(int, e().split()))
    
    ans = 0
    for i in map(int, e().split()):
        if k-i in a:
            ans += 1

    print(ans)
main()

