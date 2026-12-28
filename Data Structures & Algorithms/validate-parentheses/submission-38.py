class Solution:
    def isValid(self, s: str) -> bool:
        dic = {"[": "]", "(": ")", "{": "}"}

        stack = []
        for char in s:
            if char not in dic:
                if stack and dic[stack.pop()] == char:
                    continue
                else:
                    return False
            else:
                stack.append(char)
        return len(stack) == 0