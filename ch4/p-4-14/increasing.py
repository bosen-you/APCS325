def main():
    from sys import stdin
    e = stdin.readline
    
    _ = int(e())
    l = sorted(zip(map(int, e().split()), map(int, e().split())))

    stk = [float('inf')]
    for x, y in l:
        while y >= stk[-1]:
            stk.pop()
        stk.append(y)

    print(len(stk)-1)
main()

