def main():
    from sys import stdin
    e = stdin.readline

    n, p = map(int, e().split())
    l = list(map(int, e().split()))
    
    cnt = [0]*n; co = 0
    for i in l[:p]:
        cnt[i] += 1
        if cnt[i] == 1: co += 1
    
    mx = co
    for le, color in enumerate(l[p:]):
        cnt[color] += 1
        if cnt[color] == 1: co += 1
        
        cnt[l[le]] -= 1
        if cnt[l[le]] == 0: co -=1
        
        mx = max(mx, co)
    print(mx)
main()
