def main():
    from sys import stdin
    from collections import deque
    e = stdin.readline

    n, p = map(int, e().split())
    l = sorted(zip(map(int, e().split()), map(int, e().split())))

    le = mx = 0
    mx_q = deque(); mn_q = deque()
    
    for ri, (x, y) in enumerate(l):
        while mx_q and l[mx_q[-1]][1] <= y:
            mx_q.pop()
        mx_q.append(ri)

        while mn_q and l[mn_q[-1]][1] >= y:
            mn_q.pop()
        mn_q.append(ri)

        while l[ri][0] - l[le][0] > p:
            if mx_q[0] == le: mx_q.popleft()
            if mn_q[0] == le: mn_q.popleft()
            le += 1
        
        mx = max(mx, l[mx_q[0]][1] - l[mn_q[0]][1])
    print(mx)
main()
