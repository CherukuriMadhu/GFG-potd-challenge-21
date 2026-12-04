class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        V = len(adj)
        visited = [False] * V
        path = [False] * V

        def dfs(node):
            visited[node] = True
            path[node] = True

            for nei in adj[node]:
                if not visited[nei]:
                    if dfs(nei):
                        return True
                elif path[nei]:
                    return True

            path[node] = False
            return False

        for i in range(V):
            if not visited[i]:
                if dfs(i):
                    return True

        return False
