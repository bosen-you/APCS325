def main():
    from sys import stdin
    e = stdin.readline
    
    n, p = map(int, e().split())
    l = list(map(int, e().split()))
    diff = float('inf')

    for i in range(1, (1 << n)):
        isum = 0
        for j in range(n):
            if i & (1 << j):
                isum += l[j]

        if p > isum and diff > p - isum:
            diff = p - isum
    print(p - diff)
main()

