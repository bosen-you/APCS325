def main():
    from sys import stdin
    e = stdin.readline
    
    maxs = 0
    def nqr(row, p, total):
        nonlocal maxs 
        maxs = max(maxs, total)
        if row == n: return 

        valid = [True]*n
        for r, col in p:
            valid[col] = False
            i = col + row-r
            if i < n: valid[i] = False
            i = col - (row-r)
            if i >= 0: valid[i] = False
        
        for i in range(n):
            if valid[i]:
                p.append((row, i))  
                nqr(row+1, p, total + l[row][i])
                p.pop();
        nqr(row+1, p, total)
    
    n = int(e())
    l = [[i for i in map(int, e().split())] for _ in range(n)]
    
    nqr(0, [], 0)
    print(maxs)
main()

