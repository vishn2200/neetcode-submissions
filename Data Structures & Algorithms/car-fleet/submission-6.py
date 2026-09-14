class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        d = dict()
        n = len(position)
        for i in range(n):
            d[position[i]] = speed[i]
        position.sort()
        # position = position[::-1]
        stack = []
        if n==0:
            return 0
        else:
            res = 1
            stack.append((position[0], d[position[0]]))
            for i in range(1,n):
                cur = position[i]
                while (target-stack[-1][0])/d[stack[-1][0]] <= (target-cur)/d[cur]:
                    # print("CATCH", stack[-1], (cur, d[cur]))
                    stack.pop()
                    if len(stack) == 0:
                        break
                stack.append((cur,d[cur]))
        return len(stack)

