def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = list(map(int, e().split()))

    def area(le, ri):
        if le == ri: return 0
        if le+1 == ri: return l[le]
        
        mid = (le+ri)>>1
        idx, mn = min(enumerate(l[le: ri]))
        return max(idx*mn, area(le, mid), area(mid, ri))

    print(area(0, n))
main()
