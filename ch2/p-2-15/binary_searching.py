def main():
    from sys import stdin
    from itertools import accumulate
    from bisect import bisect_left
    e = stdin.readline
    
    n, m = map(int, e().split())
    l = tuple(accumulate(map(int ,e().split())))
    
    room = 0
    for q in map(int, e().split()):
        if room > 0: q += l[room-1]
        if q > l[-1]:
            room = 0; q -= l[-1]
        
        if l[room] < q:
            room = bisect_left(l, q)
        
        room = (room+1)%n
    
    print(room)
main()
