import sys
input = sys.stdin.readline 

def main():
    n, q = map(int, input().split())
    exercise = list(map(int, input().split()))
    res = 0

    reqs = [0] * (n+1)
    for _ in range(q):
        l, r = map(int, input().split())
        reqs[l-1] += 1        
        reqs[r] -= 1
    freq = []
    current = 0
    for i in range(n):
        current += reqs[i]
        freq.append(current)

    freq = sorted(freq, reverse=True)
    exercise = sorted(exercise, reverse=True)

    res = sum(f * e for f, e in zip(freq, exercise))
    print(res)    

if __name__ == "__main__":
    main()