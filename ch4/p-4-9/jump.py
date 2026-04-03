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
    
    r = 0; jump = (l[-1]-l[0])//2
    while jump:
        while not check(r+jump):
            r += jump
        jump //= 2
    
    print(r+1)
main()
