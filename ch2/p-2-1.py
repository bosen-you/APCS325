def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = sorted(set(map(int, e().split())))

    print(len(l)); print(' '.join(map(str, l)))
main()

