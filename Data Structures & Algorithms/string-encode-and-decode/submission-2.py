class Solution:

    def encode(self, strs: List[str]) -> str:
        buffer = []

        for s in strs:
            buffer.append(str(len(s)))
            buffer.append('|')
            buffer.append(s)
        
        encoded_string = "".join(buffer)

        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0

        while i < len(s):
            j = i
            
            while s[j] != '|':
                j += 1
            
            length = int(s[i:j])
            i = j + 1
            j = i + length
            decoded_strs.append(s[i:j])
            i = j
        
        return decoded_strs

