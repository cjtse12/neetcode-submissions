class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        recordS = {}
        recordT = {}
        for i in range(len(s)):
            recordS[s[i]] = 1 + recordS.get(s[i], 0)
            recordT[t[i]] = 1 + recordT.get(t[i], 0)
        
        return recordS == recordT
