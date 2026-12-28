class Solution:
    def isValid(self, s: str) -> bool:
        dic = {"[": "]", "(": ")", "{": "}"}

        stack = []
        for char in s:
            if char not in dic:
                if stack:
                    if dic[stack.pop()] != char:
                        return False
                    continue
                else:
                    return False
            else:
                stack.append(char)
        return len(stack) == 0