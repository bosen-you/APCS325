def main():
    from sys import stdin
    from bisect import bisect_left
    e = stdin.readline
    
    n, p = map(int, e().split())
    l = [0] + list(map(int, e().split())) + [p]

    def cut(left, right):
        if right - left <= 1: return 0
        m = (l[left] + l[right]) // 2
        k = bisect_left(l, m)-1
        if l[right] - l[k+1] > l[k] - l[left]:
            k += 1
        return l[right] - l[left] + cut(left, k) + cut(k, right)
    print(cut(0, n+1))
main()

