def main():
    from sys import stdin
    from itertools import accumulate
    e = stdin.readline
    
    _ = e()
    job = sorted(zip(map(int, e().split()), map(int, e().split())), key=lambda x: x[0]/x[1] if x[1] else 1001)
    
    sums = cur = 0
    for t, w in job:
        cur += t
        sums += cur*w
    
    print(sums)
main()

