# Longest consecutive subsequence
# https://www.geeksforgeeks.org/problems/longest-consecutive-subsequence2449/1



def longestConsecutiveSubsequence(arr):
    num_set = set(arr)
    max_len = 0

    for num in arr:
        if num - 1 not in num_set:
            current = num
            length = 1

            while current + 1 in num_set:
                current += 1
                length += 1

            max_len = max(max_len, length)

    return max_len


print(longestConsecutiveSubsequence([2, 6, 1, 9, 4, 5, 3]))      
print(longestConsecutiveSubsequence([1, 9, 3, 10, 4, 20, 2]))     
print(longestConsecutiveSubsequence([15, 13, 12, 14, 11, 10, 9])) 
