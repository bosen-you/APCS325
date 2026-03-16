# notice: negative division in python

def main():
    from sys import stdin
    e = stdin.readline
    
    stk = []
    s = e(); i = 0
    while i < len(s):
        if s[i].isdigit():
            stk.append(int(s[i]))
        elif s[i] == "-":
            stk.append(-int(s[i+1])); i += 1
        elif s[i] == "*":
            stk.append(stk.pop()*int(s[i+1])); i+= 1
        elif s[i] == "/":
            prev = stk.pop()
            ans = abs(prev) // int(s[i+1])
            stk.append(ans if prev > 0 else -ans); i += 1
        i += 1
    print(sum(stk))
main()
