"""
Valid Palindrome (Easy)
https://leetcode.com/problems/valid-palindrome/

Pattern: Two Pointers
Time: O(n)
Space: O(1)

Notes: Two pointers, one at each end. Skip characters that are not letters or digits, compare the rest in lowercase, and move both pointers inward. Any mismatch means False. Re-solved Dec 14: 2/4 at first because the last line said return False; after the loop it must be return True. Before Run, walk one true and one false case through each return.
"""

from typing import List


class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0 , len(s) - 1
        
        while l < r:
            while l < r and not s[l].isalnum():
                l += 1
                
            while r > l and not s[r].isalnum():
                r -= 1
                
            if s[l].lower() != s[r].lower():
                return False 
            
            l, r = l + 1, r - 1
            
        return True
