class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dir = {}
        t_dir = {}
        for ch in s:
            s_dir[ch] = s_dir.setdefault(ch, 0) + 1
        for ch in t:
            t_dir[ch] = t_dir.setdefault(ch, 0) + 1
        eq = True
        for key, val in s_dir.items():
            eq = (t_dir.get(key, False) & t_dir.get(key, False) == val)
        return (eq & (len(s_dir) == len(t_dir)))
