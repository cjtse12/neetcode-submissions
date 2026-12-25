class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)))
            res.append('#')
            res.append(s)
        return "".join(res)


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            # This must be a number by construct
            # in slicing, the list includes i but stops before j
            length = int(s[i:j])
            i = j + 1
            j = i + length

            res.append(s[i:j])
            
            i = j
        return res