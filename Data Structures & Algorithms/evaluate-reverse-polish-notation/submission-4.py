class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # iterate throguh the list of strs
        # if the str is an int than put into a stack
        # if the str is a operator then apply the operator 
        # put result back into the stack and conintue iterating through the list

        stack = []

        for token in tokens:
            if token == '+':
                stack.append(stack.pop() + stack.pop())
            elif token == '-':
                a = stack.pop()
                b = stack.pop()
                stack.append(b - a)
            elif token == '*':
                stack.append(stack.pop() * stack.pop())
            elif token == '/':
                a = stack.pop()
                b = stack.pop()
                stack.append(int(float(b) / a))
            else:
                stack.append(int(token))
        return stack[0]
