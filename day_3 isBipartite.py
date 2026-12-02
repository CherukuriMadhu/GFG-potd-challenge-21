class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        n = len(adj)
        color = [-1] * n

        def dfs(u, c):
            color[u] = c

            for v in adj[u]:
                if color[v] == -1:
                    if not dfs(v, 1 - c):
                        return False

                elif color[v] == color[u]:
                    return False

            return True

        for i in range(n):
            if color[i] == -1:
                if not dfs(i, 0):
                    return False

        return True
