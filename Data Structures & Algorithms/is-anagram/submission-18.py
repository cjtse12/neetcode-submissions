class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #two pointer algorithim
        
        if len(s) != len(t):
            return False

        #s and t contain lowercase so we can use list to track

        s_track = [0] * 26
        t_track = [0] * 26

        for i in range(len(s)):
            s_track[ord(s[i]) - ord('a')] += 1
            t_track[ord(t[i]) - ord('a')] += 1
        
        return t_track == s_track