# Count pairs with given sum
# https://www.geeksforgeeks.org/problems/count-pairs-with-given-sum5022/1



def findPairs(arr):
    arr.sort() 
    seen = set()
    result = []

    left, right = 0, len(arr) - 1
    while left < right:
        s = arr[left] + arr[right]
        if s == 0:
            if (arr[left], arr[right]) not in seen:
                result.append([arr[left], arr[right]])
                seen.add((arr[left], arr[right]))
            left += 1
            right -= 1
        elif s < 0:
            left += 1
        else:
            right -= 1

    return result

print(findPairs([-1, 0, 1, 2, -1, -4]))    
print(findPairs([6, 1, 8, 0, 4, -9, -1, -10, -6, -5])) 
