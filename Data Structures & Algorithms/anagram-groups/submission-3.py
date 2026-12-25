class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        #create a dict, Keys are the tuples of (word tracker), values are
        # a list of the corresponding words

        #word tracker is going to be a list of zeros tracking freq of
        #letters

        res = defaultdict(list)

        for s in strs:
            count = [0] * 26
            for letter in s:
                count[ord(letter) - ord('a')] += 1
            res[tuple(count)].append(s)
        
        return list(res.values())