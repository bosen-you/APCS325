def main():
    from sys import stdin
    e = stdin.readline
   
    def rec(le, ri, up, do):
        if (ri-le) <= 1 or (do-up) <= 1: return 0
        
        sum_up = sum(l[up][le:ri])
        cost_up = min(ri-le - sum_up, sum_up) + rec(le, ri, up+1, do)

        sum_do = sum(l[do-1][le:ri])
        cost_do = min(ri-le - sum_do, sum_do) + rec(le, ri, up, do-1)
        
        sum_le = sum( l[i][le] for i in range(up, do) )
        cost_le = min(do-up - sum_le, sum_le) + rec(le+1, ri, up, do)

        sum_ri = sum( l[i][ri-1] for i in range(up, do))
        cost_ri = min(do-up - sum_ri, sum_ri) + rec(le, ri-1, up, do)

        return min(cost_up, cost_do, cost_le, cost_ri)
        
    m, n = map(int, e().split())
    l = [[i for i in map(int, e().split())] for _ in range(m)]
    
    print(rec(0, n, 0, m))
   
main()

