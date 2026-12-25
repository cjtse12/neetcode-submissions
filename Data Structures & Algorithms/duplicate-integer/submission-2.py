class Solution:
    def hasDuplicate(self, nums: List[int]):
        set1 = set()
        
        for n in nums:
            if n in set1:
                return True
            set1.add(n)

        return False
            


         