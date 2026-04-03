def main():
    from sys import stdin
    e = stdin.readline
    
    _ = int(e())
    
    mxd = 0; mn = float('inf')
    for i in map(int, e().split()):
        mxd = max(mxd, i-mn)
        mn = min(mn, i)
    
    print(mxd)
main()

