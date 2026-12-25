class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # sliding window alg
        # iterate through r
        # max the window until
        # valid window - max_freq > k
        #   shrink l 
        # Recalculate max valid string
        
        tracker = {}
        # num = key, freq = val
        res = 0
        l = 0
        most_freq = 0

        for r in range(len(s)):
            tracker[s[r]] = tracker.get(s[r], 0) + 1
            most_freq = max(most_freq, tracker[s[r]])

            while (r - l + 1) - most_freq > k:
                tracker[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        
        return res