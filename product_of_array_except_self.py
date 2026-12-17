"""
Product of Array Except Self (Medium)
https://leetcode.com/problems/product-of-array-except-self/

Pattern: Arrays and Hashing
Time: O(n)
Space: O(1) extra

Notes: First pass stores the product of everything to the left of each index. Second pass, right to left, multiplies in a running product of everything to the right. No division needed. Fixes: lead with an overview, explain why and not just syntax, end with the trace [1, 2, 3, 4] -> [24, 12, 8, 6].
"""

from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums) 
        answer = [1] * n 
        
        prefix = 1
        for i in range(n): 
            answer[i] = prefix 
            prefix *= nums[i]
            
        suffix = 1
        for i in range(n -1, -1, -1):
            answer[i] *= suffix
            suffix *= nums[i]
            
        return answer
