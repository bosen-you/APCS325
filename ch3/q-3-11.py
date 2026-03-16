def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = list(map(int, e().split()))
    
    cnt = [0]*n; le = mx = 0
    for ri, color in enumerate(l):
        cnt[color] += 1

        if cnt[color] > 1:
            while l[le] != color:
                cnt[l[le]] -= 1; le += 1
            cnt[color] -= 1; le += 1
        
        mx = max(mx, ri-le+1)
    print(mx)
main()

