class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # base case: both length diff
        if len(s) != len(t):
            return False
        sMap = {}
        tMap = {}
        for i in range(len(s)):
            sMap[s[i]] = s[i]
            tMap[t[i]] = t[i]

        return True if sMap == tMap else False
