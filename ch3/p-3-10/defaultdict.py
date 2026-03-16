def main():
    from sys import stdin
    from collections import defaultdict
    e = stdin.readline
    
    n = int(e())
    l = list(map(int, e().split()))

    d = defaultdict(int); le = 0
    mx = co = mn_dis = 0
    for ri, color in enumerate(l):
        if color not in d: co += 1
        d[color] += 1

        while d[l[le]] > 1:
            d[l[le]] -= 1; le += 1
        
        if co > mx:
            mx = co; mn_dis = ri-le+1
        else:
            mn_dis = min(mn_dis, ri-le+1)
    print(mn_dis)
main()

