def main():
    from sys import stdin
    e = stdin.readline
    
    p = 1000000007
    def mat(a, b, c, t):
        nonlocal ans
        if t == 0: 
            ans = a
            return 0
        mat( (a+b)%p, a, b, t-1)
    
    for i in map(int, stdin):
        if i == -1: break
        ans = 0
        mat(1, 1, 0, i-2)
        print(ans)

main()

