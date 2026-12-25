class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Have left and right pointers
        # Move pointers after iteration
        # if right pointer is shorter move right
        # if left pointer is shorter move left
        
        l = 0
        r = len(heights) - 1
        max_area = l * r

        while l < r:
            curr_area = min(heights[l], heights[r]) * (r - l)
            max_area = max(curr_area, max_area)

            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        return max_area
