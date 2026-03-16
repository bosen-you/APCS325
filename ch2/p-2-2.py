def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = tuple(map(int, e().split()))
    mp = {v: k for k, v in enumerate(sorted(set(l)))}

    print(' '.join(map(str, map(mp.get, l))))
main()

