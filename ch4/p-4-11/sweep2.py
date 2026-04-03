def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    p = sorted(list(list(map(int, e().split())) for _ in range(n)))

    ans = 0; st = en = -1
    for le, ri in p:
        if le > en:
            ans += en-st
            st, en = le, ri
        else:
            en = max(en, ri)
    
    ans += en-st
    print(ans)
main()

