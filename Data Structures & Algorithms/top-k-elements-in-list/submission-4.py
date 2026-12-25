class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numToCount = {}
        
        for num in nums:
            numToCount[num] = numToCount.get(num, 0) + 1
        
        CountToNum = defaultdict(list)
        for num, count in numToCount.items():
            CountToNum[count].append(num)
        
        res = []

        for freq in sorted(CountToNum.keys(), reverse = True):
            for num in CountToNum[freq]:
                if len(res) == k:
                    return res
                res.append(num)
                
        return res