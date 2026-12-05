class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans = [0 for x in range(len(temperatures))]
        stack = []
        for i,temp in enumerate(temperatures):
            while i > 0 and len(stack) > 0:
                pTemp,pIndex = stack[-1][0],stack[-1][1]
                if temp > pTemp:
                    ans[pIndex] = i - pIndex
                    stack.pop()
                else:
                    break
            stack.append((temp,i))
        return ans