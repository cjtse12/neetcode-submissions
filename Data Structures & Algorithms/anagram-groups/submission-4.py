class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            tracker = [0] * 26
            for c in s:
                tracker[ord(c) - ord('a')] += 1
            res[tuple(tracker)].append(s)
        
        return list(res.values())