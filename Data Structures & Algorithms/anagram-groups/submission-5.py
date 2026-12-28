class Solution:
    def countLetters(self, s: str ) -> List[int]:
        counts = [0] * 26
        for ch in s:
            counts[ord(ch) - ord("a")] += 1
        return counts
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            sig = tuple(self.countLetters(s))
            d[sig] = d.get(sig, []) + [s]
        return list(d.values())