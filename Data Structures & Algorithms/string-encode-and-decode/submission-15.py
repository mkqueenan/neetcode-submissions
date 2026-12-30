class Solution:

    def encode(self, strs: List[str]) -> str:
        out = []
        for s in strs:
            prefix = str(len(s)) + '#'
            newS = prefix + s
            out.append(newS)
        return "".join(out)
    def decode(self, s: str) -> List[str]:
        out = []
        while s:
            delimIdx = s.index('#')
            length = int(s[0:delimIdx])
            startIdx = delimIdx + 1
            out.append(s[startIdx:startIdx + length])
            s = s[startIdx + length:]
        return out
