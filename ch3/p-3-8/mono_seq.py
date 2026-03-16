def main():
    from sys import stdin
    e = stdin.readline
    
    n, p = map(int, e().split())
    l = list(map(int, e().split()))
    
    dmx = 0
    mx_seq = []; headmx = 0
    mn_seq = []; headmn = 0

    for i, v in enumerate(l):
        while headmx < len(mx_seq) and mx_seq[-1][0] <= v:
            mx_seq.pop()
        mx_seq.append((v, i))
        if mx_seq[headmx][1] <= i-p: headmx += 1

        while headmn < len(mn_seq) and mn_seq[-1][0] >= v:
            mn_seq.pop()
        mn_seq.append((v, i))
        if mn_seq[headmn][1] <= i-p: headmn += 1

        dmx = max(dmx, mx_seq[headmx][0]-mn_seq[headmn][0])
    
    print(dmx)
main()

