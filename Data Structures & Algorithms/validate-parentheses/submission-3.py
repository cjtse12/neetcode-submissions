class Solution:
    def isValid(self, s: str) -> bool:
        #stack
        # Tracks the open brackets
        # newer additions shoudl be removed from stack earlier
        # loop through the close brackets and check the newest should be its corresponding open. 
        closeToOpen = {')':'(', ']':'[','}':'{'}
        stack = []
        for bracket in s:
            if bracket in closeToOpen:
                # current brackert is a close and we need to check if the latest is open bracket
                if stack and stack[-1] == closeToOpen[bracket]:
                    #correct open to close order
                    stack.pop()
                else: 
                    # incorrect open to close order 
                    return False
            # bracket must be an open, so lets add to stack 
            else:
                stack.append(bracket)
        
        return True if not stack else False