class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l= 0
        valid_chars = set()
        max_length = 0
        for r in range(len(s)):
            # when we meet a duplicate element of the element on the right pointer
            while s[r] in valid_chars:
                valid_chars.remove(s[l])
                l += 1
            valid_chars.add(s[r])
            max_length = max(max_length, r-l+1)
        return max_length
        