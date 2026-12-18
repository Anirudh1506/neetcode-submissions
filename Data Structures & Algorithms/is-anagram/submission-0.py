class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = {}
        for letter in s:
            if letter in s_dict:
                s_dict[letter] = s_dict[letter] + 1
            else:
                s_dict[letter] = 1
        for letter in t:
            if letter not in s_dict:
                return False
            else:
                s_dict[letter]-=1
            if s_dict[letter] == 0:
                s_dict.pop(letter)
        return len(s_dict)==0