def main():
    from sys import stdin
    e = stdin.readline
    
    s = e()
    
    total = idx = 0
    def draw(leng):
        nonlocal idx, total
        token = s[idx]; idx += 1
        if token == "2":
            for _ in range(4):
                draw(leng//2)
        elif token == "1":
            total += leng*leng
       
    draw(int(e()))
    print(total)
    
main()

