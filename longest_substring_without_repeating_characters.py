"""
Longest Substring Without Repeating Characters (Medium)
https://leetcode.com/problems/longest-substring-without-repeating-characters/

Pattern: Sliding Window
Time: O(n)
Space: O(min(n, charset))

Notes: Keep a window from l to r with a hash set of the characters inside it. For each r, while s[r] is already in the set, remove s[l] and move l up by one (the for loop already moves r). Then add s[r], measure the window as r - l + 1, and keep the max. Fixes: the while checks s[r], not s[l]; add s[r] after the while, inside the for loop.
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        longest = 0
        n = len(s)
        charSet = set()

        for r in range(n):
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1

            charSet.add(s[r])
            w = r - l + 1
            longest = max(longest, w)

        return longest
