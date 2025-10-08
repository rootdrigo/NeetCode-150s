class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #condiciones para return false
        # - diferente length
        # - there is an unique letter on one of them
        len1 = len(s)
        len2 = len(t)
        print(len1)
        print(len2)
        aux_set = set((s))
        if len1 != len2:
            print("diff length")
            return False
        before = len(aux_set)
        for (i,char) in enumerate(t):
            aux_set.add(char)
        if before != len(aux_set):
            print("aux_set")
            print(len(aux_set))
            return False
        return True
