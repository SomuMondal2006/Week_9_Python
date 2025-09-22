# Implement separate chaining
# https://www.geeksforgeeks.org/problems/separate-chaining-in-hashing-1587115621--124916/0



def separateChaining(hashSize, arr):
    hashtable = [[] for _ in range(hashSize)]

    for num in arr:
        idx = num % hashSize
        hashtable[idx].append(num)

    return hashtable


def formatHashtable(hashtable):
    result = []
    for slot in hashtable:
        if slot:
            result.append("->".join(map(str, slot)))
        else:
            result.append("")
    return result


arr1 = [6, 4, 10, 13, 5]
hashSize1 = 4
ht1 = separateChaining(hashSize1, arr1)
print(ht1) 
print(formatHashtable(ht1))  

arr2 = [12, 45, 36, 86, 10]
hashSize2 = 3
ht2 = separateChaining(hashSize2, arr2)
print(ht2) 
print(formatHashtable(ht2))  
