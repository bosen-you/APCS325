def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = list(map(int, e().split()))
    p = 10009; res = 0

    for i in range(1, (1 << n)):
        prod = 1
        for j in range(n):
            if i & (1 << j):
                prod = (prod*l[j]) % p
        
        if prod == 1: res += 1
    
    print(res)
main()

