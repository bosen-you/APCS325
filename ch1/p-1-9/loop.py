def main():
    from sys import stdin
    e = stdin.readline
    
    def nqr(p, n):
        if len(p) == n: return 1
        
        total = 0
        for i in range(n):
            valid = True
            for r, col in enumerate(p):
                if col == i or abs(col-i) == len(p)-r:
                    valid = False
                    break

            if valid:
                p.append(i)
                total += nqr(p, n)
                p.pop()
        return total
    
    for n in range(1, 12):
        print(nqr([], n))
main()

