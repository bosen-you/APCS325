def main():
    from sys import stdin
    from bisect import bisect_left
    e = stdin.readline
    
    n = int(e())
    l = sorted(list(tuple(map(int, e().split())) for _ in range(n)))

    def dis(le, ri):
        if le+1 == ri: return 10**9
            
        mid = (le+ri)//2
        d = min(dis(le, mid), dis(mid, ri))
        
        left = [v for v in l[le: mid] if v[0]>l[mid][0]-d]
        right = [v for v in l[mid: ri] if v[0]<l[mid][0]+d]
        i = 0
        for x, y in right:  
            while i < len(left) and left[i][1] <= y-d:
                i += 1
            idx = i
            while idx < len(left) and left[idx][1] < y+d:
                d = min(d, abs(x-left[idx][0])+abs(y-left[idx][1]))
                idx += 1
        
        tmp = []; j = mid
        for v in l[le: mid]:
            while j < ri and l[j][1] < v[1]:
                tmp.append(l[j])
                j += 1
            tmp.append(v)

        l[le: le+len(tmp)] = tmp
        return d
    print(dis(0, n))
main()
