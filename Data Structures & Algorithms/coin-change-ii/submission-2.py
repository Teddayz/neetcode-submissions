class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        res = 0

        n = len(coins)
        dp = [[0] * (amount + 1) for _ in range(n)]

        for i in range(amount + 1):
            if i % coins[0] == 0:
                dp[0][i] = 1

        for i in range(n):
            dp[i][0] = 1

        # print(dp)
        for i in range(1, n):
            for j in range(1, amount + 1):
                if j - coins[i] >= 0:
                    dp[i][j] = dp[i - 1][j] + dp[i][j - coins[i]]
                else:
                    dp[i][j] = dp[i - 1][j]

        # print(dp)
        return dp[n - 1][amount]