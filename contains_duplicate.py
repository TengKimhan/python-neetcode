# 217. Contains Duplicate
from typing import List

def contains_duplicate(nums: List[int]) -> bool:
    dictionary = dict()
    for num in nums:
        if num in dictionary.keys():
            return True
        dictionary[num] = 1
    return False

# Test Cases:
print(contains_duplicate(nums = [1,2,3,1]))
print(contains_duplicate(nums = [1,2,3,4]))
print(contains_duplicate(nums = [1,1,1,3,3,4,3,2,4,2]))