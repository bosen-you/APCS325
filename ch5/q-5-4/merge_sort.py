def main():
    from sys import stdin
    e = stdin.readline
    
    def inv(le, ri):
        if le+1 == ri: return 0

        m = (le+ri)>>1
        w = inv(le, m) + inv(m, ri)

        tmp = []; j = m
        for v in l[le: m]:
            while j < ri and l[j] < v:
                tmp.append(l[j])
                j += 1
            tmp.append(v)
            w += j-m
        l[le: le+len(tmp)] = tmp
        return w

    n = int(e())
    l = list(map(int, e().split()))
    print(inv(0, n))
main()
