class Solution:
    def isValid(self, s: str) -> bool:
        tracker = {')':'(', ']':'[', '}':'{'}
        
        # if the bracket is a open
        # then add to a stack
        # if it is a close then 

        stack = []

        for i in s:
            # must be a close
            if i in tracker:
                if stack and stack[-1] == tracker[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
    
        return True if not stack else False

            
