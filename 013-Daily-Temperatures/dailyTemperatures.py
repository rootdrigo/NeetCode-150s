class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []
        
        for ind,tem in enumerate(temperatures):
            while stack and tem > stack[-1][0]:
                stackTem,stackInd = stack.pop()
                result[stackInd] = ind - stackInd
            stack.append((tem,ind))

        return result
