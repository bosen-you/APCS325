def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = sorted(list(list(map(int, e().split())) for _ in range(n)))

    cur_l, cur_r = l[0]; ans = cur_r-cur_l
    for nxt_l, nxt_r in l[1:]:
        if cur_r >= nxt_l and nxt_r > cur_r:
            ans += (nxt_r-cur_r)
            cur_r = nxt_r
        elif nxt_l > cur_r:
            ans += nxt_r-nxt_l
            cur_l, cur_r = nxt_l, nxt_r
    
    print(ans)
main()
