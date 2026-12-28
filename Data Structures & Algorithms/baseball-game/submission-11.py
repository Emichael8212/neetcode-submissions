class Solution:
    def calPoints(self, operations: List[str]) -> int:
        temp = []
        total = 0

        for char in operations:
            if char == "+":
                temp.append(temp[-1] + temp[-2])
                total += temp[-1]
            elif char == "D":
                temp.append(temp[-1] * 2)
                total += temp[-1]
            elif char == "C":
                inval = temp.pop()
                total -= inval
            else:
                temp.append(int(char))
                total += int(char)
        return total 