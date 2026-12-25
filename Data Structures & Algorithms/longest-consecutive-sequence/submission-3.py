class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # out numbers in a set
        # that way duplicates wont be seen/mess us up
        tracker = set(nums)
        res = 0
        for num in tracker:
            if num - 1 not in tracker:
                # then we know we can start a sequence and continue looking
                count = 0
                while num in tracker:
                    count += 1
                    num += 1
                res = max(count, res)
        return res
