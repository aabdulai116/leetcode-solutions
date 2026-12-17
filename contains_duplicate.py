"""
Contains Duplicate (Easy)
https://leetcode.com/problems/contains-duplicate/

Pattern: Arrays and Hashing
Time: O(n)
Space: O(n)

Notes: Walk the list with a set: if the number is already in the set, return True, else add it. Return False after the loop. Mock rating 7/10. Fixes: watch indentation and don't call the set like a function (numSet, not numSet()), walk one example, state complexity, reread before Run.
"""

from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        numSet= set()
        
        for i in nums: 
            if i in numSet:
                return True
            
            numSet.add(i) 
            
            
        return False
