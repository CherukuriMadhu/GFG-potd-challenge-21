class Solution:
    def longCommSubstr(self, s1: str, s2: str) -> int:
        n = len(s1)
        m = len(s2)
        dp = [0] * (m + 1)
        ans = 0
        for i in range(1, n + 1):
            for j in range(m, 0, -1):
                if s1[i - 1] == s2[j - 1]:
                    dp[j] = dp[j - 1] + 1
                    ans = max(ans, dp[j])
                else:
                    dp[j] = 0
        return ans