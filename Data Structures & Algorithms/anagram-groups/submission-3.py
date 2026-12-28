class Solution:
    def countLetters(self, s: str ) -> List[int]:
        counts = [0] * 26
        for ch in s:
            counts[ord(ch) - ord("a")] += 1
        return counts
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            d[str(self.countLetters(s))] = d.get(str(self.countLetters(s)), []) + [s]
        return list(d.values())