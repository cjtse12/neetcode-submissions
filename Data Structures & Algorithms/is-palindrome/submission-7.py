class Solution:
    def isPalindrome(self, s: str) -> bool:
        #two pointer algorithim
        #left and right checking if same character
        # func to check if char is a word or number
        
        l = 0
        r = len(s) - 1

        while l < r:
            while l < r and  not self.isAlphaNum(s[l]):
                l += 1
            while l < r and  not self.isAlphaNum(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True






    
    def isAlphaNum(self, s: str) -> bool:
        return (ord('a') <= ord(s) <= ord('z') or
                ord('A') <= ord(s) <= ord('Z') or
                ord('0') <= ord(s) <= ord('9')
        )