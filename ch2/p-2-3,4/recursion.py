def main():
    from sys import stdin
    e = stdin.readline
    
    x, y, p = map(int, e().split())
    
    def exp(x, y):
        if y == 0: return 1
        elif y & 1: return exp(x, y-1)*x%p
        
        t = exp(x, y//2)%p
        return t*t%p

    print(exp(x, y))
main()

