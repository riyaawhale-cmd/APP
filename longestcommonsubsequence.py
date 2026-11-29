class LCS:

    def find_lcs(self, s1, s2):
        m = len(s1)
        n = len(s2)

        dp = [[0 for j in range(n + 1)]
              for i in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):

                if s1[i - 1] == s2[j - 1]:
                    dp[i][j] = 1 + dp[i - 1][j - 1]

                else:
                    dp[i][j] = max(
                        dp[i - 1][j],
                        dp[i][j - 1]
                    )

        # Finding the LCS sequence
        i = m
        j = n
        result = []

        while i > 0 and j > 0:

            if s1[i - 1] == s2[j - 1]:
                result.append(s1[i - 1])
                i -= 1
                j -= 1

            elif dp[i - 1][j] > dp[i][j - 1]:
                i -= 1

            else:
                j -= 1

        result.reverse()

        print("Longest Common Subsequence:", ''.join(result))
        print("Length of LCS:", dp[m][n])


s1 = input("Enter first sequence: ")
s2 = input("Enter second sequence: ")

obj = LCS()
obj.find_lcs(s1, s2)
