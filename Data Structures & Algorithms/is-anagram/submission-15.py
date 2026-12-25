class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        trackerS = {}
        trackerT = {}

        for i in range(len(s)):
            trackerS[s[i]] = 1 + trackerS.get(s[i], 0)
            trackerT[t[i]] = 1 + trackerT.get(t[i], 0)

        return trackerS == trackerT