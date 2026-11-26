class Solution:
    def minWindow(self, s: str, t: str) -> str:
        substr = ""
        #brute force
        for i in s:
            for j in t:
                if i == j:
                    substr = substr + j
        return substr
