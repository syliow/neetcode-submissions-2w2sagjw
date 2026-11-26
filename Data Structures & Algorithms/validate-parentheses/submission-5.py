class Solution:
    def isValid(self, s: str) -> bool:
        bracketMap = {"]": "[", ")": "(", "}": "{"}
        stack = []
        for bracket in s:
            # idea: pop if close bracket, push if open
            if bracket in bracketMap:
                stack.pop()
            else:
                # open
                stack.append(bracket)

        return True if len(stack) == 0 else False
