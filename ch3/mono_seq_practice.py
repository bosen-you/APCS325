def main():
    from sys import stdin
    from collections import deque
    e = stdin.readline
    
    n, k = map(int, e().split())
    l = list(map(int, e().split()))
    
    mx = 0
    mx_q = deque(); mn_q = deque()
    for ri, temp in enumerate(l):
        while mx_q and l[mx_q[-1]] <= temp:
            mx_q.pop()
        mx_q.append(ri)
        if mx_q[0] <= ri-k: mx_q.popleft()

        while mn_q and l[mn_q[-1]] >= temp:
            mn_q.pop()
        mn_q.append(ri)
        if mn_q[0] <= ri-k: mn_q.popleft()

        mx = max(mx, l[mx_q[0]]-l[mn_q[0]])
    print(mx)
main()

