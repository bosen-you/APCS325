def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = sorted((list(map(int, e().split())) for _ in range(n)), key=lambda x: x[1])

    endtime = -1; ans = 0
    for st, end in l:
        if st > endtime:
            ans += 1
            endtime = end
    print(ans)
main()

