def main():
    from sys import stdin
    e = stdin.readline
    
    for _ in range(int(e())):
        n = int(e())
        a = map(int, e().split()); b = map(int, e().split())
        l = sorted(zip(b, a))

        time = 0
        for d, t in l:
            time += t
            if time > d: 
                print("no")
                break
        else:
            print("yes")
main()
