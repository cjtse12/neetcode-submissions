class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        check = []
        for letter in s:
            check = check + [letter]
        for letter in t:
            if letter not in check:
                return False
            check.remove(letter)
        
        return True
            
            

    
            
                
            