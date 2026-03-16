def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = list(map(int, e().split()))
    
    d = {}; le = 0
    mx = co = mn_dis = 0
    for ri, color in enumerate(l):
        if color in d:
            d[color] += 1
        else:
            d[color] = 1; co += 1

        while d[l[le]] > 1:
            d[l[le]] -= 1; le += 1
        
        if co > mx:
            mx = co; mn_dis = ri-le+1
        elif co == mx:
            mn_dis = min(mn_dis, ri-le+1)
    print(mn_dis)
main()

