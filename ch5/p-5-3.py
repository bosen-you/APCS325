def main():
    from sys import stdin
    e = stdin.readline
    
    def merge_sort(le, ri):
        if le+1 == ri: return 

        m = (le+ri)>>1
        merge_sort(le, m)
        merge_sort(m, ri)

        tmp = []; ridx = m
        for v in l[le: m]:
            while ridx < ri and l[ridx] < v:
                tmp.append(l[ridx])
                ridx += 1
            tmp.append(v)
        
        l[le: le+len(tmp)] = tmp
        return 

    l = list(map(int, e().split()))
    merge_sort(0, len(l))
    print(l)
main()
