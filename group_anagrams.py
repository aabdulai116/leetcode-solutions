"""
Group Anagrams (Medium)
https://leetcode.com/problems/group-anagrams/

Pattern: Arrays and Hashing
Time: O(n*k)
Space: O(n*k)

Notes: Anagrams share letter counts, so a 26-slot count tuple is the key. defaultdict(list) groups words. O(n*k) time and space.
"""

from typing import List
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        
        for word in strs: 
            count = [0] * 26 
            
            for ch in word:
                count[ord(ch) - ord('a')] += 1

                
            hashmap[tuple(count)].append(word)
            
        return list(hashmap.values())
