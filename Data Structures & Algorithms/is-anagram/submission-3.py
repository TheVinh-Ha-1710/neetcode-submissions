class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        char_1 = {}
        char_2 = {}

        for char in s:
            if char not in char_1:
                char_1[char] = 1
            else:
                char_1[char] += 1
        
        for char in t:
            if char not in char_2:
                char_2[char] = 1
            else:
                char_2[char] += 1

        return char_1 == char_2