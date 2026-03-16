def main():
    from sys import stdin
    e = stdin.readline
    
    n, p = map(int, e().split())
    l = [0] + list(map(int, e().split())) + [p]
    h = [10*9+1] + list(map(int, e().split())) + [10**9+1]
     
    stk = [0]; total = maxs = 0
    for i in range(1, n+1):
        if l[i]-h[i] >= l[stk[-1]] or l[i]+h[i] <= l[i+1]:
            total += 1; maxs = max(maxs, h[i])

            while l[stk[-1]]+h[stk[-1]] <= l[i+1]:
                idx = stk.pop()
                total += 1; maxs = max(maxs, h[idx])
        else:
            stk.append(i)
        
    print(total); print(maxs)
main()

