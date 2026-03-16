def main():
    from sys import stdin
    from bisect import bisect_left
    from itertools import accumulate, starmap
    e = stdin.readline
    
    n, k = map(int ,e().split())
    l = list(map(int, e().split()))
    
    p = tuple(accumulate(l, initial=0))
    p_w = [0]
    for i in range(n):
        p_w.append(p_w[i] + (i+1)*l[i])
    
    # notice one-based
    def cut(left, right, times):
        nonlocal k
        if right - left + 1 < 3 or times == k: return 0 

        weight = p_w[right]-p_w[left-1]; ave = p[right]-p[left-1]
        
        idx = 0; mins = float('inf')
        for i in range(left+1, right):
            if mins > abs(weight - i*ave):
                mins = abs(weight - i*ave); idx = i
                
        return l[idx-1] + cut(left, idx-1, times+1) + cut(idx+1, right, times+1)
    
    print(cut(1, n, 0))
main()

