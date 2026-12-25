class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # put elements in a set
        # removes dupes and fast look up time 

        tracker = set(nums)
        res = 0

        for n in tracker:
            # if n - 1 is present then skip
            # if n - 1 not in tracker then start sequence
            if n - 1 not in tracker:
                length = 1
                while n + length in tracker:
                    length += 1
                res = max(res, length)

        return res