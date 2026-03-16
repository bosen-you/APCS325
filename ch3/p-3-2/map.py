def main():
    from sys import stdin

    mp = {"(": 0, "[": 1, "{": 2, "}": 3, "]": 4, ")": 5}
    check = False
    for s in stdin:
        stk = []
        for ch in map(mp.get, s.strip()):
            if ch < 3:
                stk.append(ch)
            else:
                if stk.pop() + ch != 5:
                    check = True
                    break
        print("no" if stk or check else "yes")
main()
