class Solution:

    def to_count_dict(self, word: str):
        count_dict = {}

        for letter in word:
            if letter not in count_dict.keys():
                count_dict[letter] = 1
            
            else:
                count_dict[letter] += 1

        return count_dict

    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False

        s_count_dict = self.to_count_dict(s)
        t_count_dict = self.to_count_dict(t)

        for key, val in s_count_dict.items():
            if t_count_dict.get(key, None) is None:
                return False
            
            if t_count_dict[key] != s_count_dict[key]:
                return False


        return True