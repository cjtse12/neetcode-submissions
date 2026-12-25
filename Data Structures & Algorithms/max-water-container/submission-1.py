class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # two pointer alg
        # width always shrinking
        # change the smaller height for larger height

        l = 0
        r = len(heights) - 1
        max_area = (r - l) * min(heights[r], heights[l])
        
        while l < r:
            if heights[r] > heights[l]:
                l += 1
            else: 
                r -= 1
            curr = (r - l) * min(heights[r], heights[l])
            max_area = max(max_area, curr)
        
        return max_area