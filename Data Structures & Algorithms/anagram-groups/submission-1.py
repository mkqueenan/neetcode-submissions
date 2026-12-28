class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            chars = "".join(sorted(s))
            d[chars] = d.get(chars, []) + [s]
        return list(d.values())