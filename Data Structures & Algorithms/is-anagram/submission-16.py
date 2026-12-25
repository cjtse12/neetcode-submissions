class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_stack = {}
        for i in s:
            if i in s_stack:
                s_stack[i] += 1
            else:
                s_stack[i] = 1

        t_stack = {}
        for i in t:
            if i in t_stack:
                t_stack[i] += 1
            else:
                t_stack[i] = 1
        
        return t_stack == s_stack