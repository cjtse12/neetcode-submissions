class Solution:
    # Alg
    # Encoded string will start with a integer
    # following the int, we will have # that denotes end of int
    # following the # we will have the actual string  
    def encode(self, strs: List[str]) -> str:
        res = ''

        for s in strs:
            res += (str(len(s)))
            res += ('#')
            res += (s)
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        #start of the int
        i = 0
        # Iterate through the string to get the len of the word
        while i < len(s):
            # end of the int
            j = i
            while s[j] != '#':
                j += 1
            
            length = int(s[i:j])

            #capture the word

            i = j + 1
            j = i + length

            word = s[i:j]

            res.append(word)

            i = j


        return res



        