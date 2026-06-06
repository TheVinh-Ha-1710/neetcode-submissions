class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_char_1 = {}
        count_char_2 = {}

        for c in s:
            if c not in count_char_1:
                count_char_1[c] = 1
            else:
                count_char_1[c] += 1
        
        for c in t:
            if c not in count_char_2:
                count_char_2[c] = 1
            else:
                count_char_2[c] += 1

        return count_char_1 == count_char_2