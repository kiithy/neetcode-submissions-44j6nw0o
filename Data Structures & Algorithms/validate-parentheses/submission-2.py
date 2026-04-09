class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        valid_closes = [']', '}', ')']
        for char in s:
            if char == "(":
                stack.append(")")
            elif char == "{":
                stack.append("}")
            elif char == "[":
                stack.append("]")
            elif char in valid_closes:
                if len(stack) == 0:
                    return False
                if stack[len(stack)-1] == char:
                    stack.pop()
                    continue
                else:
                    return False

        if len(stack) != 0:
            return False
        else:
            return True

            
