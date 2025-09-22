# Hackerrank: Ransom note (hash table)
# https://www.hackerrank.com/challenges/ctci-ransom-note/problem



import math
import os
import random
import re
import sys
import collections

def checkMagazine(magazine, note):
    """
    Checks if a ransom note can be formed from words in a magazine.

    Args:
        magazine: A list of strings representing the words available.
        note: A list of strings representing the words needed for the note.
    """
    magazine_counts = collections.Counter(magazine)

    for word in note:
        if magazine_counts[word] > 0:
            magazine_counts[word] -= 1
        else:
            print("No")
            return

    print("Yes")

if __name__ == '__main__':
    first_multiple_input = input().rstrip().split()

    m = int(first_multiple_input[0])

    n = int(first_multiple_input[1])

    magazine = input().rstrip().split()

    note = input().rstrip().split()

    checkMagazine(magazine, note)