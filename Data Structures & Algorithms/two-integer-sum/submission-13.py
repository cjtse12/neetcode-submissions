class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        tracker = {} 
        for i, s in enumerate(nums):
            complement = target - s
            if complement in tracker.keys():
                return [tracker[complement], i]
            else:
                tracker[s] = i