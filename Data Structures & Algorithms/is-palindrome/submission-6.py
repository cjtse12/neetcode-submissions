class Solution:
    def isPalindrome(self, s: str) -> bool:
        # two pointer alg

        l = 0
        r = len(s) - 1

        while l < r:
            while l < r and not self.alphaNum(s[l]):
                l += 1
            while l < r and self.alphaNum(s[r]) ==  False:
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True

    
    
    
    
    
    
    
    def alphaNum(self, charc: str) -> bool:
        return (ord('a') <= ord(charc) <= ord('z') or 
                ord('0') <= ord(charc) <= ord('9') or
                ord('A') <= ord(charc) <= ord('Z'))