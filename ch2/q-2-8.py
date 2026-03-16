def main():
    from sys import stdin
    e = stdin.readline
    
    n, p = map(int, e().split())
    
    for i in map(int, e().split()):
        print(pow(i, -1, p), end=" ")    
main()

