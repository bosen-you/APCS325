def main():
    from sys import stdin
    from operator import itemgetter
    e = stdin.readline
    
    n = int(e())
    l = list(map(int, e().split()))

    def area(le, ri):
        if le >= ri: return 0
        if le+1 == ri: return l[le]
        
        idx, mn = min(enumerate(l[le: ri]), key=itemgetter(1))
        return max((ri-le)*mn, area(le, le+idx), area(le+idx+1, ri))

    print(area(0, n))
main()
