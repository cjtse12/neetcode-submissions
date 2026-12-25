class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        
        for num in nums:
            counter[num] = 1 + counter.get(num, 0)

        #dict of nums and their counts

        #we want ranked list of frequent numbers

        freq = defaultdict(list)

        for num, count in counter.items():
            freq[count].append(num)
        
        res = []
        for i in sorted(freq, reverse = True):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res