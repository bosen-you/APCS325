def main():
    from sys import stdin
    e = stdin.readline
    
    x, y, n = map(int, e().split())
    p = 1000000009
    i = 1; j = 0
    while n > 0:
        if n & 1: 
            i, j = (i*x + 2*j*y)%p, (i*y + j*x)%p
        x, y = (x*x + 2*y*y)%p, (2*x*y)%p
        n >>= 1
    print(i, j)
main()

