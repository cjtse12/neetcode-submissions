class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        mp = {}
        
        for index, num in enumerate(nums):
            new_target = target - num

            if new_target in mp:
                return [mp[new_target], index]
            
            mp[num] = index
    
