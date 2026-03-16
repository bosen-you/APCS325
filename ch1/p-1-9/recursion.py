def main():
    from sys import stdin
    e = stdin.readline
    
    def nqr(p, n):
        if len(p) == n: return 1

        total = 0; valid = [True]*n
        for r, col in enumerate(p):
            valid[col] = False
            i = col + len(p)-r
            if i < n: valid[i] = False
            i = col - (len(p)-r)
            if i >= 0: valid[i] = False

        for i in range(n):
            if valid[i]: 
                p.append(i)
                total += nqr(p, n)
                p.pop()
        return total

    for n in range(1, 12):
        print(nqr([], n))
main()

