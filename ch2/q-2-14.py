def main():
    from sys import stdin
    e = stdin.readline
    
    n, inp, w = map(int, e().split())
    l = sorted([(val, idx) for idx, val in enumerate(map(int, e().split()))])
    sink = [0]*(n-1)
    
    le = 0; ri = n-1
    while True:
        if ri - le == 1: 
            sink[le] = w
            break
        while True:
            maxh, idx = l.pop()
            if le <= idx < ri: break
        
        h = w // (ri-le)
        if h >= maxh: 
            sink[le: ri] = [h]*(ri-le)
            break

        if inp >= idx: 
            h = w // (ri-idx)
            if h >= maxh:
                sink[idx: ri] = [maxh]*(ri-idx)
                w -= (ri-idx)*maxh 
                ri = idx 
                inp = idx-1
            else:
                le = idx
        else:
            h = w // (idx-le)
            if h >= maxh: 
                sink[le: idx] = [maxh]*(idx-le)
                w -= (idx-le)*maxh
                le = inp = idx
            else:
                ri = idx

    print(*sink)
main()

