class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        tracker = {} # keys are the numbers # values are the positions of their respective numbers in the lsit 


        for index, number, in enumerate(nums):
            goal = target - number
            
            if goal in tracker:
                return [tracker[goal], index]
            
            tracker[number] = index