class Solution:
    def isValid(self, s: str) -> bool:
        strMap = {
            ")": "(",
            "]": "[",
            "}": "{"
        }
        stack = []

        #idea: check chara
        #if close , we pop
        #if open, we push
        #final stack must be empty
        for c in s:
            if c in strMap:
                if c == strMap[c]:
                    stack.pop()
            else:
                stack.append(c)
        
        if stack:
            return True
        else: 
            return False