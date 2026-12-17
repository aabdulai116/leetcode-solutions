"""
Longest Consecutive Sequence (Medium)
https://leetcode.com/problems/longest-consecutive-sequence/

Pattern: Arrays and Hashing
Time: O(n)
Space: O(n)

Notes: Put nums in a set. A number starts a run only if number minus 1 is not in the set. From each start, count up while number plus length is in the set, and keep the max. Set over map because you only check whether a number is there. Re-solved Dec 14, all tests passed. Fix: space is O(n) because of the set; any set, map or copy you build counts toward space.
"""

from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set(nums) 
        longest = 0 
        
        for i in hashset: 
            if (i - 1 ) not in hashset: 
                length = 0 
                
                while (i + length) in hashset:
                    length += 1 
                    longest = max(longest, length)
                    
        return longest
