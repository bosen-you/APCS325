def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = sorted(zip(map(int, e().split()), map(int, e().split())))
    
    time = profit = 0
    for t, d in l:
        time += t
        profit += d-time
    print(profit)
main()

