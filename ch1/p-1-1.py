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
            return 2*x-1
        elif token == 'g':
            x = expr()
            y = expr()
            return x + 2*y -3
        else:
            return int(token)
    print(expr())
main()
