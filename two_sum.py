"""
Two Sum (Easy)
https://leetcode.com/problems/two-sum/

Pattern: Arrays and Hashing
Time: O(n)
Space: O(n)

Notes: Map each number to its index. For each num, needed = target - num; if needed is already in the map, return [map[needed], i], otherwise store num. Check before inserting. Two pointers only fits the sorted version (Two Sum II). Mock rating 8/10. Fix: no stray return after the loop.
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        
        for i, num in enumerate(nums):
            needed = target - num 
            
            if needed in hashmap: 
                return [hashmap[needed], i]
            
            hashmap[num] = i
