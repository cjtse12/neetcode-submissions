class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #foward and backward passes
        # start with a list of 1
        # then we grab from original and do the passes

        res = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        return res