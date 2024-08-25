class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        start = result = 0
        for i, c in enumerate(s):
            if c in seen and seen[c] >= start:
                start = seen[c] + 1
            seen[c] = i
            result = max(result, i - start + 1)
        return result
