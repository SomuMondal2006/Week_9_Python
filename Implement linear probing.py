# Implement linear probing
# https://www.geeksforgeeks.org/problems/linear-probing-in-hashing-1587115620/0



def linear_probing(arr, m):
    hashtable = [-1] * m
    inserted = {}

    for num in arr:
        if num in inserted:
            continue

        idx = num % m
        start_idx = idx
        placed = False

        while hashtable[idx] != -1:
            idx = (idx + 1) % m
            if idx == start_idx: 
                break

        if hashtable[idx] == -1:
            hashtable[idx] = num
            inserted[num] = idx

    return hashtable

print(linear_probing([3, 11, 10], 3))   
print(linear_probing([4, 14, 24, 44], 10))  
print(linear_probing([5, 5, 5, 5, 5], 5))  
