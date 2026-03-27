import sys
input = sys.stdin.readline 

def main():
    n, k = map(int, input().split())
    points = [0] + list( map( int, input().split() ) )
    points.append(n)
    # print(points)
    res = ''
    # итерируемся с конца Ы
    i = len(points) - 1
    while points[i] != 0:
        # проверяем возможно ли перепрыгнуть на 2 шага сзади 
        if i>1 and points[i] - points[i-2] == 2:
            i -= 2
            res += '2'        
        elif points[i] - points[i-1]  <= 2:
            res += f"{points[i] - points[i-1]}"
            i -= 1
        else:
            # для инверсии
            res = '-1'
            print(res)
            break
    if res != '-1':
        print(len(res))
        print( res[::-1])

if __name__ == "__main__":
    main()