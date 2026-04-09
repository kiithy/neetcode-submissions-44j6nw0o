class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        chars = {}
        l = 0
        output = 0
        for r in range(len(s)):
            chars[s[r]] = chars.get(s[r], 0) + 1

            while (r-l+1) - max(chars.values()) > k:
                chars[s[l]] -= 1
                l += 1

            output = max(output, (r-l+1))

        return output
        
