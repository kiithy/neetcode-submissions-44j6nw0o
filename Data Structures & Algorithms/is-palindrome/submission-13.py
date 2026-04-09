class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(e for e in s if e.isalnum())
        r = len(s) - 1
        l = 0
        while l < r:
            if s[l].isalnum() == False:
                l += 1
            if s[r].isalnum() == False:
                r -= 1
            if s[l].lower() == s[r].lower():
                print(s[l], s[r])
                r -= 1
                l += 1
                continue
            else:
                print(s[l], s[r])
                return False

        return True
