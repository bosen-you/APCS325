def main():
    from sys import stdin
    e = stdin.readline
    
    _ = e()
    obj = sorted(zip(map(int, e().split()), map(int, e().split())), key=lambda x: x[0]/x[1])

    sums = cur = 0
    for w, f in obj:
        sums += cur*f
        cur += w
    
    print(sums)
main()

