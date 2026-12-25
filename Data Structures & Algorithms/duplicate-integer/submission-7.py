class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        history = []
        for i in nums:
            if i in history:
                return True
            history += [i]
        return False