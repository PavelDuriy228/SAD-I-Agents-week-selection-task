import sys
input = sys.stdin.readline 

def init_list(n):
    arts = []
    for i in range(n):
        inp = list(map(int, input().split()))   
        # print(inp)
        inp = set(inp)
        for j in inp:
            arts.append([i, j])
    
    arts = sorted(arts, key = lambda item: item[1])
    
    return arts

def main():
    n, m = map(int, input().split())
    
    BEST = []
    BEST_VALUE = float('inf')
    arts = init_list(n)
    left = 0
    count_epochs = {i:0 for i in range(n)}
    covered = 0
    best_sum = float('inf')
    current_sum = 0
    for right in range(len(arts)):
        right_epoch = arts[right][0]
        right_val = arts[right][1]
        count_epochs[right_epoch] += 1
        
        if count_epochs[right_epoch] == 1:
            current_sum += right_val
            covered += 1

        # пока все эпохи есть
        while covered == n:
            diff = right_val - arts[left][1]
            
            if diff < BEST_VALUE or (diff == BEST_VALUE and current_sum < best_sum):
                BEST = [left, right]
                BEST_VALUE = diff
                best_sum = current_sum
            
            left_epoch = arts[left][0]
            left_val = arts[left][1]
            count_epochs[left_epoch] -= 1
            
            if count_epochs[left_epoch] == 0:
                current_sum -= left_val
                covered -= 1
            left += 1

    # print(BEST)
    res = []
    wased_epochs = set()
    for i in range(BEST[0], BEST[1]+1):
        if arts[i][0] not in wased_epochs:
            res.append(arts[i][1])
            wased_epochs.add(arts[i][0])

    print(' '.join(map(str, res)))    

if __name__ == "__main__":
    main()