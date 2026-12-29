class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {')': '(', ']': '[', '}': '{'}
    # given input of a string i need to determine if it is valid
    # i can go through it and check if its 

        stack = []
        for char in s:
            if (char == '(' or char == '[' or char == '{' ):
                stack.append(char)
            elif (stack):
                if (stack[-1] == pairs[char]):
                    stack.pop()
                else:
                    return False
            else:
                return False

        return len(stack) == 0