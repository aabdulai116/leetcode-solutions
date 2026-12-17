"""
Valid Anagram (Easy)
https://leetcode.com/problems/valid-anagram/

Pattern: Arrays and Hashing
Time: O(n)
Space: O(1) for lowercase letters

Notes: Different lengths means False. One dict: count up for each letter of s, down for each letter of t, then every value must be 0. Counter(s) == Counter(t) also works. Mock rating 8/10. Fixes: keep variable names consistent and don't forget the final return True.
"""

from typing import List


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        hashmap = {}
        
        for i in s:
            hashmap[i] = hashmap.get(i, 0) + 1 
            
        for i in t:
            hashmap[i] = hashmap.get(i, 0) - 1
            
        for i in hashmap.values(): 
            if i != 0:
                return False
            
            
        return True
