def main():
    from sys import stdin
    e = stdin.readline
    
    n = int(e())
    l = sorted(map(int, e().split()))
    p = sorted(map(int ,e().split()))

    ei = win = 0
    for our in p:
        if our > l[ei]:
            win += 1; ei += 1

    print(win)
main()

