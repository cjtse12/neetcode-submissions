class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # two pointer algorithim
        # one pointer at the left, one at the right
        # if the number is too large, move the left pointer down
        # if the number is too small, more the right pointer up

        l = 0
        r = len(numbers) - 1

        while l < r:
            if numbers[l] + numbers[r] > target:
                r -= 1
            elif numbers[l] + numbers[r] < target:
                l += 1
            else:
                # we found the target
                return [l + 1, r + 1]