"""
Two Sum II - Input Array Is Sorted (Medium)
https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

Pattern: Two Pointers
Time: O(n)
Space: O(1)

Notes: Solved before Dec 14; added to the tracker on Dec 14. Array is sorted, so put l at the start and r at the end. If the sum is too small move l right, too big move r left, equal returns [l + 1, r + 1] (1-indexed). Rehearsing it again tonight.
"""

from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        res = [] 
        
        l , r = 0 , len(numbers) - 1
        
        while l < r: 
            total = numbers[l] + numbers[r]
            
            if total < target:
                l += 1
                
            elif total > target:
                r -= 1
                
            else:
                res.append(l + 1)
                res.append(r + 1) 
                break 
            
        return res
