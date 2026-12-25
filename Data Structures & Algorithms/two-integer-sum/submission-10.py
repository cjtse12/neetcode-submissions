class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        tracker = {}
        # keys are the actual numbers 
        # values are the index of the respective number

        for i, j in enumerate(nums):
            
            remainder = target - j

            if remainder in tracker:
                return [tracker[remainder], i]

            tracker[j] = i
        