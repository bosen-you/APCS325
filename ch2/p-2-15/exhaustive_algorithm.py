def main():
    from sys import stdin
    e = stdin.readline
    n, m = map(int, e().split())
    l = list(map(int, e().split()))
    
    room = 0
    for q in map(int, e().split()):
        while q > 0:
            q -= l[room]
            room = (room+1)%n
    
    print(room)
main()
