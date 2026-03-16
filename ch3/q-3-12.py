def main():
    from sys import stdin
    from collections import defaultdict
    e = stdin.readline

    m, n = map(int, e().split())
    l = list(map(int, e().split()))

    cnt = defaultdict(int); le = ans = co = 0
    for color in l[:m]:
        if not cnt[color]: co += 1
        cnt[color] += 1
    if co == m: ans += 1

    for color in l[m:]:
        lcolor = l[le]
        cnt[lcolor] -= 1; le += 1
        if cnt[lcolor] == 0: co -= 1

        if not cnt[color]: co += 1
        cnt[color] += 1
        
        if co == m: ans += 1
    print(ans)
main()
