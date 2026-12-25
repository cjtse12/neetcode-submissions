class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        tracker_s = {}
        tracker_t = {}

        if len(s) != len(t):
            return False
        
        
        for i in range(len(s)):
            tracker_s[s[i]] = tracker_s.get(s[i], 0) + 1
            tracker_t[t[i]] = tracker_t.get(t[i], 0) + 1
        
        return tracker_s == tracker_t
