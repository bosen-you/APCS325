def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    pmx = mx = 0
    for p in map(int, e().split()):
        pmx = max(pmx, 0)+p
        mx = max(mx, pmx)
    
    print(mx)
main()

