class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_counter = Counter(s)
        t_counter = Counter(t)
        for c, count in s_counter.items():
            if not c in t_counter or count != t_counter[c]:
                return False
        return True