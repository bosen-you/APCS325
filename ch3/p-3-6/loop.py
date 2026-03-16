def main():
    from sys import stdin
    e = stdin.readline
    
    n, p = map(int, e().split())
    l = list(map(int, e().split()))
    h = list(map(int, e().split()))
    tree = [[0, 0]] + [[l[i], h[i]] for i in range(n)] + [[p, 0]]
    
    print(tree)
    total = high = 0
    while True:
        tmp = [[0, 0]]
        
        for i in range(1, len(tree)-1):
            if tree[i][0] - tree[i][1] >= tree[i-1][0] \
               or tree[i][0] + tree[i][1] <= tree[i+1][0]:
                total += 1; high = max(high, tree[i][1])
            else:
                tmp.append(tree[i])
        tmp.append([p, 0])
        
        if len(tmp) == len(tree): break
        tree = tmp
    print(total); print(high)
main()  

