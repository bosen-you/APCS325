def main():
    from sys import stdin
    from bisect import bisect_left, insort
    e = stdin.readline
    
    n, k = map(int, e().split())

    ps = [0]; psum = 0
    best = float('-inf')
    for v in map(int, e().split()):
        psum += v
        idx = bisect_left(ps, psum-k)
        
        if idx < len(ps):
            best = max(best, psum-ps[idx]) 
        
        insort(ps, psum)
    
    print(best)
main()

