class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stk = []
        for op in operations:
            try: stk.append(int(op))
            except ValueError:
                if op == '+':
                    val = stk[-1] + stk[-2]
                    stk.append(val)
                elif op == 'D':
                    val = stk[-1] * 2
                    stk.append(val)
                elif op == 'C':
                    stk.pop()
        return sum(stk)