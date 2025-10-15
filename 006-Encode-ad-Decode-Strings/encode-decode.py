class Solution:

    def encode(self, strs: List[str]) -> str:
        str_res = ""
        for word in strs:
            length = len(word)
            str_res += "\\" + str(length) + "/" + word
        returnstr_res

    def decode(self, s: str) -> List[str]:
        list_res = []
        for i, ch in enumerate(s):
            if ch = "\\":
                end = s[i+1:].find("/")
                w_length = s[i+1:i+1+end]
                if w_length.isnumeric():
                    w_length = int(w_length)
                    list_res.append(s[i+end+2:i+end+2+w_length])
                    i += i+end+2+w_length
        #\  4   /    neet   \  4/code
        #i end +1   length  +1
        return list_res
