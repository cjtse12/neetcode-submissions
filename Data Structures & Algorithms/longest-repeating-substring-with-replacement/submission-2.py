class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # for every additional char
        # we increase the size of the window 
        # if the number of replacements needed is too much
        # we move up l
        # then recalc the max_string size
        
        l = 0
        track = {}
        max_freq = 0
        res = 0

        for r in range(len(s)):
            track[s[r]] = track.get(s[r], 0) + 1
            max_freq = max(max_freq, track[s[r]])
            while r - l + 1 - max_freq > k:
                track[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res