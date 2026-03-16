def main():
    from sys import stdin
    e = stdin.readline
    
    print(pow(*map(int, e().split())))
main()

