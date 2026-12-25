class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []

        for char in tokens:
            if char == '+':
                stack.append(stack.pop() + stack.pop())
            elif char == '*':
                stack.append(stack.pop() * stack.pop())
            elif char == '-':
                numTwo = stack.pop()
                numOne = stack.pop()
                stack.append(numOne - numTwo)
            elif char == '/':
                numTwo = stack.pop()
                numOne = stack.pop()
                stack.append(int(numOne / numTwo))
            else:
                stack.append(int(char))
        return stack[0]