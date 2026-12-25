class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding window/ two pointer alg 
        # l moves window to non-repeating string
        # r is iterated for for loop

        l = 0
        res = 0
        tracker = {}

        for r in range(len(s)):
            if s[r] in tracker:
                l = max(l, tracker[s[r]] + 1)
            tracker[s[r]] = r
            res = max(res, r - l + 1) 
        return res