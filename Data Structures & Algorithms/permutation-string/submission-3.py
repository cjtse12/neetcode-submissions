class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # if s1 bigger than s2, then s1 cant be found inside s2
        # sliding window size of s1 moves up itervierly on s2
        # at each iteration, we check if the exact words are found in both
        # Where this is true is where we see a perm in s1
        
        if len(s1) > len(s2):
            return False
        
        oneCount = [0] * 26
        twoCount = [0] * 26

        for i in range(len(s1)):
            oneCount[ord(s1[i]) - ord('a')] += 1
            twoCount[ord(s2[i]) - ord('a')] += 1
        
        # now that everything is in a dictionary
        # we check current matches

        matches = 0
        for i in range(26):
            matches += 1 if oneCount[i] == twoCount[i] else 0
        
        l = 0
        for r in range(len(s1), len(s2)):
            if matches == 26:
                return True
            
            index = ord(s2[r]) - ord('a')
            twoCount[index] += 1
            if twoCount[index] == oneCount[index]:
                matches += 1
            elif twoCount[index] == oneCount[index] + 1:
                matches -= 1
            
            index = ord(s2[l]) - ord('a')
            twoCount[index] -= 1
            if twoCount[index] == oneCount[index]:
                matches += 1
            elif twoCount[index] == oneCount[index] - 1:
                matches -= 1
            
            l += 1
        
        return matches == 26










