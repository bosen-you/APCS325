def main():
    from sys import stdin
    e = stdin.readline

    n = int(e())
    l = list(map(int, e().split()))
    p = 10009; res = 0

    def rec(idx, prod):
        nonlocal res
        if idx >= n:
            if prod == 1: res += 1
            return 

        rec(idx+1, (prod*l[idx]) %p)
        rec(idx+1, prod)
    
    rec(0, 1)
    print(res-1)
main()

