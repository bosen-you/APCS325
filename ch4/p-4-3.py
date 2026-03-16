def main():
    from sys import stdin
    from itertools import accumulate
    e = stdin.readline
    
    _ = e()
    l = sorted(map(int, e().split()))

    print(sum(accumulate(l)))
main()

