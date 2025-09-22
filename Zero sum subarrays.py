# Zero sum subarrays
# https://www.geeksforgeeks.org/problems/zero-sum-subarrays1825/1



from collections import defaultdict

def countZeroSumSubarrays(arr):
    prefix_sum = 0
    count = 0
    freq = defaultdict(int)

    for num in arr:
        prefix_sum += num

        if prefix_sum == 0:
            count += 1

        count += freq[prefix_sum]

        freq[prefix_sum] += 1

    return count


print(countZeroSumSubarrays([0, 0, 5, 5, 0, 0])) 
print(countZeroSumSubarrays([6, -1, -3, 4, -2, 2, 4, 6, -12, -7])) 
print(countZeroSumSubarrays([0])) 
