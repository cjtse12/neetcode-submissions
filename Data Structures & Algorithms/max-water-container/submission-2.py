class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #two_pointer algorithim
        # shrinking l or r is always going to shrink the width
        # shrink the smaller pointer for potential for taller pointer greater area

        l = 0
        r = len(heights) - 1
        res = min(heights[l], heights[r]) * (r - l)

        while l < r:
            if heights[l] > heights[r]:
                r -= 1
            elif heights[l] <= heights[r]:
                l += 1
            res = max(res, min(heights[l], heights[r]) * (r - l))
        return res