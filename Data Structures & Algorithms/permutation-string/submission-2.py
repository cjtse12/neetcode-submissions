class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # if s1 is larger than s2 than s1 perm cannot be found in s2

        #track words and their counts in a list using ord
        # if at any time the trackers equal each other, then there must be a permutation of s1 in s2

        if len(s1) > len(s2):
            return False
        
        oneCounter = [0] * 26
        twoCounter = [0] * 26

        for i in range(len(s1)):
            oneCounter[ord(s1[i]) - ord('a')] += 1
            twoCounter[ord(s2[i]) - ord('a')] += 1
        
        # if at all 26 instances both trackers equal, then there must be a perm of s1 in s2

        matches = 0
        for i in range(26):
            matches += 1 if oneCounter[i] == twoCounter[i] else 0
        
        #using sliding window we move up positions to check other positions of s2

        l = 0
        for r in range(len(s1), len(s2)):
            if matches == 26:
                return True
            # add the new right char
            index = ord(s2[r]) - ord('a')
            twoCounter[index] += 1
            if twoCounter[index] == oneCounter[index]:
                matches += 1
            elif twoCounter[index] == oneCounter[index] + 1:
                matches -= 1
            
            #delete the old left char
            index = ord(s2[l]) - ord('a')
            twoCounter[index] -= 1
            if twoCounter[index] == oneCounter[index]:
                matches += 1
            elif twoCounter[index] == oneCounter[index] - 1:
                matches -= 1
            l += 1
        
        return matches == 26