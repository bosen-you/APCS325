def main():
    from sys import stdin
    e = stdin.readline
    
    _ = int(e())
    l = sorted(zip(map(int, e().split()), map(int, e().split())))

    total = 0; y_max = -1
    for x, y in l[::-1]:
        if y > y_max:
            total += 1; y_max = y
    print(total)
main()

