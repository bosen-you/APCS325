def main():
    from sys import stdin
    e = stdin.readline
    
    print(eval(e().strip().replace("/", "//")))
main()

