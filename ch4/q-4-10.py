def main():
    from sys import stdin
    e = stdin.readline
    
    n, m = map(int, e().split())
    l = list(map(int, e().split()))

    le = max(l)-1; ri = sum(l);
    while le+1 < ri:
        mid = (le+ri)>>1
        en = mid; ts = 0
        for i in l:
            if i > en:
                en = mid
                ts += 1
            en -= i
        
        if ts > m:
            le = mid+1
        else:
            ri = mid-1
        
    print(ri)
main()

