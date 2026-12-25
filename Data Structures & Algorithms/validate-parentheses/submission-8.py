class Solution:
    def isValid(self, s: str) -> bool:
        # if it is an open then add to a stack
        # new opens should be placed at the top of the stack
        # if it is a close then the top of the stack should be counter part

        closeToOpen = {']':'[','}':'{', ')':'('}
        stack = []
        
        for i in s:
            if i in closeToOpen:
                if stack and stack[-1] == closeToOpen[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        
        return True if not stack else False