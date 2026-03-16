def main():
    from sys import stdin
    from collections import defaultdict
    e = stdin.readline
    
    m, n = map(int, e().split())
    l = []; mp = defaultdict(int); ans = 0
    for _ in range(n):
        ff = (1 << m)-1; team = 0
        for ch in e().strip():
            team |= 1 << (ord(ch) - 0x41)
        
        target = ff ^ team
        ans += mp[target]
        mp[team] += 1
   
    print(ans)
main()

