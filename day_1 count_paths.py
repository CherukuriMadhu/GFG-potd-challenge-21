class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        m = (10**9) + 7
        n = len(adj)
        dp = [-1]*n
        def dfs(u):
            if u == v:
                return 1
            if dp[u] != -1:
                return dp[u]
            path = 0
            for i in adj[u]:
                path= (path + dfs(i)) % m 
            dp[u] = path
            return path
        return dfs(u)    