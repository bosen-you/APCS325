def main():
    from sys import stdin
    e = stdin.readline
    
    def subarr(le, ri):
        if le > ri: return 0
        elif le+1 == ri: return max(l[le], 0)

        m = (le+ri) >> 1
        largest = max(subarr(le, m), subarr(m, ri))

        lsum = lmax = 0
        rsum = rmax = 0

        for i in range(m-1, le-1, -1):
            lsum += l[i]
            lmax = max(lmax, lsum)
        
        for i in l[m: ri]:
            rsum += i
            rmax = max(rmax, rsum)
        
        return max(largest, lmax+rmax)
    
    n = int(e())
    l = list(map(int, e().split()))
    print(subarr(0, n))
main()

