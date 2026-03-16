def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = list(map(int, e().split()))
    d = {v: k for k, v in enumerate(sorted(l))}
    l = list(map(d.get, l))
    
    cnt = [0]*n; le = 0
    mx = co = mn_dis = 0
    
    for ri, color in enumerate(l):
        if not cnt[color]: co += 1
        cnt[color] += 1

        while cnt[l[le]] > 1:
            cnt[l[le]] -= 1; le += 1
        
        if co > mx:
            mx = co; mn_dis = ri-le+1
        elif co == mx:
            mn_dis = min(mn_dis, ri-le+1)
    print(mn_dis)
main()

