class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        check = []
        if len(s) != len(t):
            return False
        for i in s:
            check += [i]
        for i in t:
            if i not in check:
                return False
            check.remove(i)
        return True