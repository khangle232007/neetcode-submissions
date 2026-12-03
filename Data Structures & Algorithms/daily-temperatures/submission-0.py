class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # push all the index of the days still wait for warmer day into stack
        result = [0] * len(temperatures)
        stack = [] #pair:[temp, index]

        for index, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                old_index = stack[-1][1]
                days = index - old_index
                result[old_index] = days
                stack.pop()
            
            stack.append([temp, index])
        return result


