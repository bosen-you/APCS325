def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = [float("inf")] + list(map(int, e().split()))
    S = [0]; total = 0

    for i in range(1, n+1):
        while l[S[-1]] <= l[i]:
            S.pop()
        total += i-S[-1]
        S.append(i)
    
    print(total)    
main()

