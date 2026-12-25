class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #sliding window
        # l pointer is going be most current non dupe pointer
        # r pointer we iterate through the whole list
        # mp is tracker of number positions

        l = 0
        res = 0
        tracker = {}

        for r in range(len(s)):
            # if we see a dupe,  move l
            # helps in the case where there are two sets of duplicate numbers
            if s[r] in tracker:
                l = max(l, tracker[s[r]] + 1)
            tracker[s[r]] = r
            res = max(res, r - l + 1)
        return res