class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding window problem
        # move up r incrementally
        # if r is already seen, then move up l 
        # l will be moved to the furthest along where no duplicates where found 
        # l = max(l,  ****)



        l = 0
        res = 0
        track = {}

        for r in range(len(s)):
            if s[r] in track:
                l = max(l, track[s[r]] + 1)
            track[s[r]] = r
            res = max(res, r - l + 1)
        
        return res