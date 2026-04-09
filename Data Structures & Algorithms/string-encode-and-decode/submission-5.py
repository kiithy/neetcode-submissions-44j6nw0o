class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for word in strs:
            length = str(len(word))
            end_word = length + '#' + word
            output += end_word
        return output

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j]) # s[j] assumes that they are single digit numbers.
            res.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
        return res
        
            


            
