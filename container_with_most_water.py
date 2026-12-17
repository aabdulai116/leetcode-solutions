"""
Container with Most Water (Medium)
https://leetcode.com/problems/container-with-most-water/

Pattern: Two Pointers
Time: O(n)
Space: O(1)

Notes: Pointers at both ends. Area is (r minus l) times the shorter height; keep the max in res, starting at 0. Always move the pointer on the shorter bar, because moving the taller one can't add water: height stays capped by the shorter bar while width shrinks. A plain else is fine when heights are equal. Mock rating 9/10, all 4 tests passed. Fixes: say the move condition once, cleanly (if height at left is less than height at right, move left); first area in the example is 8, not 6.
"""

from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        l, r = 0 , len(height) - 1
        
        longest_area = 0 
        
        while l < r: 
            area = (r - l) * min(height[l], height[r])
            
            longest_area = max(area, longest_area)
            
            if height[l] < height[r]:
                l += 1 
            else:
                r -= 1
                
                
        return longest_area
