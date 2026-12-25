class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tracker = set(nums)
        for i in nums:
            if i in tracker:
                tracker.remove(i)
            else:
                return True
        return False