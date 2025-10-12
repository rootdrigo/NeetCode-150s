class Solution:
    def groupAnagrams(self, strs:List[str]) -> List[List[str]]:
        char_dict = {}
        for word in strs:
            w_list = {}
            for char in sorted(word):
                w_list[char] = w_list.setdefault(char, 0) + 1
            str_w_list = str(w_list)
            if str_w_list in char_dict:
                aux_list = char_dict[str_w_list]
                aux_list.append(word)
                char_dict[str_w_list] = aux_list
            else:
                char_dict[str_w_list] = [word]
        return list(char_dict.values())
