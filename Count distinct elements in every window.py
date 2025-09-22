# Count distinct elements in every window
# https://www.geeksforgeeks.org/problems/count-distinct-elements-in-every-window/1



from collections import defaultdict

def countDistinctInWindow(arr, k):
    n = len(arr)
    if k > n:
        return []

    freq = defaultdict(int) 
    result = []

    for i in range(k):
        freq[arr[i]] += 1
    result.append(len(freq))

    for i in range(k, n):
        freq[arr[i - k]] -= 1
        if freq[arr[i - k]] == 0:
            del freq[arr[i - k]]

        freq[arr[i]] += 1

        result.append(len(freq))

    return result


print(countDistinctInWindow([1, 2, 1, 3, 4, 2, 3], 4)) 
print(countDistinctInWindow([4, 1, 1], 2))            
print(countDistinctInWindow([1, 1, 1, 1, 1], 3))        
