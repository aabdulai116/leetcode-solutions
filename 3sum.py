"""
3Sum (Medium)
https://leetcode.com/problems/3sum/

Pattern: Two Pointers
Time: O(n^2)
Space: O(1) extra (ignoring sort and output)

Notes: Re-solved Dec 14 on a mock call, 4/4 tests after one fix, rating 8/10. Sort nums. Loop i over range(len(nums)), not over the values; skip i if it equals the number before it. Two pointers l = i + 1 and r = end: sum too small move l, too big move r, on zero save the triplet, move l and skip duplicate values. Fixes: loop over indices, not values. Space: say O(1) extra, or O(n) counting Python's sort.
"""

from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            l, r = i + 1 , len(nums) - 1
            
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                
                if total < 0:
                    l += 1 
                    
                elif total > 0:
                    r -= 1 
                    
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    
                    l, r = l + 1, r - 1
                    
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1 
                        
        return res
