# Check if pair with given sum exists
# https://www.geeksforgeeks.org/problems/pair-sum-existence/1



def sumExists(arr, target):
    seen = set()
    for num in arr:
        if target - num in seen:
            return 1
        seen.add(num)
    return 0


t = int(input().strip())  
for _ in range(t):
    n = int(input().strip())
    arr = list(map(int, input().strip().split()))
    target = int(input().strip())
    print(sumExists(arr, target))
