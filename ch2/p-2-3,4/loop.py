def main():
    from sys import stdin
    e = stdin.readline
    
    x, y, p = map(int, e().split())
    t = 1
    while y > 0:
        if y & 1:
            t = t*x%p
        y >>= 1
        x = x*x%p
         
    print(t)
main()

