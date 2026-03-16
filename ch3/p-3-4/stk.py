def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    stk = [(float("inf"), -1)]; total = 0
    
    for i, h in enumerate(map(int, e().split())):
        while stk[-1][0] <= h:
            stk.pop()
        
        total += i - stk[-1][1]
        stk.append((h, i))  
    
    print(total)
main()

