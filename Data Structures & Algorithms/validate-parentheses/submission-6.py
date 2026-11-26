class Solution:
    def isValid(self, s: str) -> bool:
        bracketMap = {"]": "[", ")": "(", "}": "{"}
        stack = []
        for bracket in s:
            # idea: pop if close bracket, push if open
            if stack and bracket in bracketMap:
                prev = stack.pop()
                if prev == bracketMap[bracket]:
                    return True
                else:
                    return False
            else:
                # open
                stack.append(bracket)

        return True if len(stack) == 0 else False
