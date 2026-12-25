class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tracker = set(nums)
        # set removes duplicates so
        # so if the number was already looped in the array
        # then the duplicate number is not seen in the array anymore and there for there if evidence for a duplicate
        for i in nums:
            if i in tracker:
                tracker.remove(i)
            else:
                return True
        return False