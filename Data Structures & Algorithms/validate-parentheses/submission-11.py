class Solution:
    def isValid(self, s: str) -> bool:
        # { [ ( ) ] }
        # { [ ) ] }
        stk = []
        for ch in s:
            if ch == '{':
                stk.append('}')
            elif ch == '[':
                stk.append(']')
            elif ch == '(':
                stk.append(')')
            elif ch == '}':
                try: 
                    if ch == stk.pop():
                        continue
                    else:
                        return False
                except:
                    return False
            elif ch == ']':
                try:
                    if ch == stk.pop():
                        continue
                    else:
                        return False
                except:
                    return False
            elif ch == ')':
                try:
                    if ch == stk.pop():
                        continue
                    else:
                        return False
                except:
                    return False
        if len(stk) == 0:
            return True
        else:
            return False