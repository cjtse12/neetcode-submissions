class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for word in strs:
            tracker = [0] * 26
            for letter in word:
                tracker[ord(letter) - ord('a')] += 1
            res[tuple(tracker)].append(word)
        
        return list(res.values())