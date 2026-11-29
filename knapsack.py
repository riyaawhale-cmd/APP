class Knapsack:

    # Top-Down
    def topdown(self, wt, val, W, n, dp):

        if n == 0 or W == 0:
            return 0

        if (n, W) in dp:
            return dp[(n, W)]

        if wt[n-1] <= W:

            include = val[n-1] + self.topdown(
                wt, val, W-wt[n-1], n-1, dp)

            exclude = self.topdown(
                wt, val, W, n-1, dp)

            dp[(n, W)] = max(include, exclude)

        else:
            dp[(n, W)] = self.topdown(
                wt, val, W, n-1, dp)

        return dp[(n, W)]

    # Bottom-Up
    def bottomup(self, wt, val, W, n):

        dp = [[0 for j in range(W+1)]
              for i in range(n+1)]

        for i in range(1, n+1):
            for j in range(1, W+1):

                if wt[i-1] <= j:
                    dp[i][j] = max(
                        val[i-1] + dp[i-1][j-wt[i-1]],
                        dp[i-1][j]
                    )
                else:
                    dp[i][j] = dp[i-1][j]

        return dp[n][W]


# Main Program

wt = [1, 2, 3]
val = [10, 20, 30]
W = 5
n = len(wt)

obj = Knapsack()
dp = {}

print("Using Top-Down:", obj.topdown(wt, val, W, n, dp))
print("Using Bottom-Up:", obj.bottomup(wt, val, W, n))