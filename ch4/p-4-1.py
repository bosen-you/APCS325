def main():
    from sys import stdin
    e = stdin.readline

    coin = [50, 10, 5, 1]
    for _ in range(int(e())):
        n = int(e())

        num = 0
        for c in coin:
            num += n//c
            n %= c
    
        print(num)
main()

