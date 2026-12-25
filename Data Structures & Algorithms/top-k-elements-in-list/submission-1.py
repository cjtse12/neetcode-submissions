class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        freq = defaultdict(list)

        for num in nums:
            counts[num] = counts.get(num, 0) + 1

        for num, count in counts.items():
            freq[count].append(num)

        res = []
        for count in sorted(freq, reverse=True):
            for num in freq[count]:
                res.append(num)
                if len(res) == k:
                    return res
        return res
