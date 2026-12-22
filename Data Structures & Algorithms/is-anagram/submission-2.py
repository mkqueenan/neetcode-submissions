class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        Ss, St, = sorted(s), sorted(t)
        if Ss == St:
            return True
        else:
            return False