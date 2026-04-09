class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join([char for char in s if char.isalnum()])
        print(s)
        if (s.lower())[::-1] == s.lower():
            return True
        else:
            return False

        