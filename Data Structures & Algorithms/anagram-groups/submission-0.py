class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_dict = {}
        for word in strs:
            count_letters =[0] * 26
            for letter in word:
                count_letters[ord(letter) - ord('a')]+=1
            key = tuple(count_letters)
            if key not in anagram_dict:
                anagram_dict[key] = [word]
            else:
                anagram_dict[key].append(word)
        return list(anagram_dict.values())