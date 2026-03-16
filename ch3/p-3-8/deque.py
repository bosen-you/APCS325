def main():
    from sys import stdin
    from collections import deque
    e = stdin.readline
    
    n, p = map(int, e().split())
    l = list(map(int, e().split()))
    
    dmx = 0
    mx_q = deque(); mn_q = deque()
    for i, v in enumerate(l):
        while len(mx_q) and l[mx_q[-1]] <= v:
            mx_q.pop()
        mx_q.append(i)
        if mx_q[0] <= i-p: mx_q.popleft()

        while len(mn_q) and l[mn_q[-1]] >= v:
            mn_q.pop()
        mn_q.append(i)
        if mn_q[0] <= i-p: mn_q.popleft()
        
        dmx = max(dmx, l[mx_q[0]]-l[mn_q[0]])   
    
    print(dmx)
main()

