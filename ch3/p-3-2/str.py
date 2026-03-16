def main():
    from sys import stdin
    e = stdin.readline
   
    trans = "([{)]}\n".index
    for s in stdin:
        stk = [6]
        for ch in map(trans, s):
           if ch < 3:
                stk.append(ch+3)
           elif stk.pop() != ch:
                print("no")
                break   
        else:
            print("yes" if len(stk) <= 1 else "no")
main()
