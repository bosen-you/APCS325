def main():
    from sys import stdin
    e = stdin.readline

    n, k = map(int, e().split())
    l = sorted(map(int, e().split()))

    def check(r):
        last = -1; seg = k
        for v in l:
            if v > last:
                if seg == 0: return False
                last = v+r; seg -= 1
        return True

    r = le = 0; ri = (l[-1]-l[0])
    while le <= ri:
        mid = (le+ri)//2
        if check(mid):
            r = mid; ri = mid-1
        else:
            le = mid+1

    print(r)
main()

