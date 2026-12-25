class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Throw nums in a set
        #  o(n) time
        # for each number in nums check if num - 1 is contained
        # if there is no num - 1, it can be start of a sequence
        # if there is then skip
        # if the is a num - 1, then there is a sequence 
        # while there is a num + 1 we keep adding and tallying

        tracker = set(nums)
        longcs = 0

        for num in tracker:
            if num - 1 not in tracker:
                templcs = 1
                while num + templcs in tracker:
                    templcs += 1
                longcs = max(longcs, templcs)
        
        return longcs
                
                
