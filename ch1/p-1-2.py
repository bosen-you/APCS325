def main():
    from sys import stdin
    e = stdin.readline
    
    l = list(e().split())
    idx = 0

    def expr():
        nonlocal idx
        token = l[idx]; idx += 1

        if token == 'f':
            x = expr()
            return 2*x-3
        elif token == 'g':
            x = expr(); y = expr()
            return 2*x+y-7
        elif token == 'h':
            x = expr(); y = expr(); z = expr()
            return 3*x-2*y+z
        else:
            return int(token)
    
    print(expr())
main()
