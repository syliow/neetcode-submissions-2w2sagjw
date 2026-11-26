class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #pattern: DP -> return max profit so we need calculate all possible combo
        #subproblem: after buy, either sell coin or skip to next day
        #after sell, skip 2 days, if no sell, skip 1 day
        #2d dp: track [(index, hasBought)]
        
        #top down memoization
        dp = {}

        def dfs(i, hasBought, profit):
            #base case: out of bounds
            if i >= len(prices):
                return 0
            #memo check
            if (i, hasBought) in dp:
                return dp[(i, hasBought)]
            #recursion
            #if no coin, buy it and move to next day
            if not hasBought:
                dp[(i, hasBought)] = dfs(i + 1, True, profit - prices[i])
            #sell or no sell
            else:
                dp[(i, hasBought)] = max(
                    dfs(i + 2, not hasBought, profit + prices[i]), #sell
                    dfs(i + 1, not hasBought, profit) #no sell
                )
            return dp[(i, hasBought)]
        dfs(0, False, 0)
        return max(dp)[0]