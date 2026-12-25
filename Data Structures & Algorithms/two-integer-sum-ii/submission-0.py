class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        # two pointers
        # start at 0, end
        # if the addition of 0, end is greater than, then move down end
        # if the add of 0, end is less than, then move up 0

        l = 0
        r = len(numbers) - 1

        while l < r:
            if numbers[l] + numbers[r] > target:
                r -= 1
            elif numbers[l] + numbers[r] < target:
                l += 1
            else:
                return [l + 1, r + 1]