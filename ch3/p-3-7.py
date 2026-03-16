def main():
    from sys import stdin
    e = stdin.readline
    
    n, k = map(int, e().split())
    l = list(map(int, e().split()))

    le = sums = best = n_best = 0
    for ri in range(n):
        sums += l[ri]

        while sums > k:
            sums -= l[le]
            le += 1
        
        if sums > best: 
            best = sums; n_best = 1
        elif sums == best:
            n_best += 1
    
    print(best); print(n_best) 
main()

