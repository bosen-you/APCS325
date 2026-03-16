def main():
    from sys import stdin
    e = stdin.readline
    
    n, p = map(int, e().split())
    l = list(map(int, e().split()))
    diff = float('inf')
    
    def rec(idx, isum):
        nonlocal diff
        if idx >= n:
            if p > isum and diff > p-isum:
                diff = p-isum
            return 

        rec(idx+1, isum+l[idx])
        rec(idx+1, isum)
   
    rec(0, 0)
    print(p-diff)
main()

