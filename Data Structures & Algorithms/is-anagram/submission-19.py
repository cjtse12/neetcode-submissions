class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_tracker = [0] * 26
        t_tracker = [0] * 26

        for i in range(len(s)):
            s_tracker[ord(s[i]) - ord('a')] += 1
            t_tracker[ord(t[i]) - ord('a')] += 1
        
        return s_tracker == t_tracker
        