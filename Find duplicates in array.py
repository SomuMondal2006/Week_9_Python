# Find duplicates in array
# https://www.geeksforgeeks.org/problems/find-duplicates-in-an-array/1



def findDuplicates(arr):
    n = len(arr)
    res = []

    for i in range(n):
        index = abs(arr[i]) - 1  
        if arr[index] < 0:       
            res.append(abs(arr[i]))
        else:
            arr[index] = -arr[index]  

    return res


print(findDuplicates([2, 3, 1, 2, 3]))  
print(findDuplicates([3, 1, 2]))        
print(findDuplicates([4, 3, 2, 7, 8, 2, 3, 1])) 
