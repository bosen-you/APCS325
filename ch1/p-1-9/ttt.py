def nqr(p, n): # number of n-queen
    if len(p) == n: return 1 # successful
    total = 0
    for i in range(n): # try each column
        valid = True # check valid
        for r,col in enumerate(p):
            if col == i or abs(i-col) == len(p)-r: 
                valid = False
                break
        if valid:
            p.append(i)
            total += nqr(p, n)
            p.pop() # backtracking recover
    return total
#
for n in range(1,12):
    print(nqr([], n))
