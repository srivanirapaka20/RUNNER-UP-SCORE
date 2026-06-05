if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    
    scores = list(set(arr))   # remove duplicates
    scores.sort()             # sort in ascending order
    
    print(scores[-2])         # second highest score