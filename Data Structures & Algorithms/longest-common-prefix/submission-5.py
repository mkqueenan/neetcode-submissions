class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        l = []
        idx = 0
        try:
            common = ord(strs[0][idx])
        except:
            return ""
        working = True
        while working:
            for s in strs:
                try:
                    if ord(s[idx]) == common:
                        continue
                    else:
                        working = False
                        break
                except:
                    working = False
                    break
            if working:
                l.append(s[idx])
                idx += 1
                try:
                    common = ord(strs[0][idx])
                except:
                    break
        return "".join(l)
