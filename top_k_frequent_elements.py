"""
Top K Frequent Elements (Medium)
https://leetcode.com/problems/top-k-frequent-elements/

Pattern: Arrays and Hashing
Time: O(n)
Space: O(n)

Notes: Count each number in a dictionary, then put numbers into buckets by count (index = count). Walk buckets from the highest count down until k numbers are collected. Fixes: open with a one line summary, end with complexity.
"""

from typing import List
from collections import Counter


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums) 
        n = len(nums) 
        res = []
        
        buckets = [[] for _ in range(n + 1)]
        
        for num, freq in count.items(): 
            buckets[freq].append(num) 
            
        for freq in range( n,  0, -1):
            for num in buckets[freq]:
                res.append(num)
                
                if len(res) == k:
                    return res
