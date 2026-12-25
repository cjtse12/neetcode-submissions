class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # put nums in a set o(n)
        # for every num in nums o(n)
        # if num - 1 in set o(1)
        # then we know it cant be start of a seq
        # if num - 1 not in the set
        # then we know its the start of a sequence
        # while there is a num + 1 tally up and replace

        tracker = set(nums)
        longest = 0
        
        for num in tracker:
            if num - 1 not in tracker:
                length = 1
                while num + length in tracker:
                    length += 1
                longest = max(longest, length)
        return longest

