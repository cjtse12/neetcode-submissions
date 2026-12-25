class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        tracker = defaultdict(list)
        for string in strs:
            count = 26 * [0]
            for char in string:
                count[ord(char) - ord('a')] += 1
            tracker[tuple(count)].append(string)
        return list(tracker.values())