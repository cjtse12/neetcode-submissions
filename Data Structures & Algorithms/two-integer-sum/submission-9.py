class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        record = {}

        for i, num in enumerate(nums):
            residual = target - num
            if residual in record:
                return [record.get(residual), i]
            
            record[num] = i 