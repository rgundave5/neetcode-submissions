class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        max_sub = 0
        freq = {}
       
        for r, c in enumerate(s):
            freq[c] = freq.get(c, 0) + 1
            while freq[c] > 1:
                freq[s[l]] = freq.get(s[l], 0) - 1
                l += 1
            max_sub = max(max_sub, len(s[l:r + 1]))
        return max_sub