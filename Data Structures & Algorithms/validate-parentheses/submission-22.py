class Solution:
    def isValid(self, s: str) -> bool:
        # I am given a string and I need to return if it is valid
        # I need to go through and use the stack to figure this out

        # Trace an example
        # Questions: can the string be empty? Do I have a time constraint?
        stack = []

        for c in s:
            if (c == '(' or c == '[' or c == '{'):
                stack.append(c)

            elif (stack and c == ')' and stack[-1] == '('):
                stack.pop()
            elif (stack and c == ']' and stack[-1] == '['):
                stack.pop()
            elif (stack and c == '}' and stack[-1] == '{'):
                stack.pop()
            else: 
                return False
        if stack:
            return False
        else:
            return True
        


            


    def apply_undo(s):
        # I have been given a string as my input and I need to go through it
        # and everywhere I see a "#" I need to undo the previous action
        stack = []
        for letter in s:
            if letter == "#":
                if stack: # without this we would get an error if the first letter was #
                    stack.pop()
            else:
                stack.append(letter)
        return "".join(stack)

        # time is O(n) because one pop or push per letter which is O(1) operation.
        # space is O(n) becasue if there were no # then we would add n items to the stack

    def remove_pairs(s):
        # given a string of letters as the ouput I need to remove any equal letters
        # next to each other 
        stack = []
        for letter in s: # focus on editing the stack not the string
            if stack and stack[-1] == letter: 
                stack.pop()
            else:
                stack.append(letter)
        return "".join(stack)












