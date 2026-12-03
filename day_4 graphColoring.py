class Solution:
    def graphColoring(self, adj, m):
        n = len(adj)
        color = [-1] * n
        def isSafe(node, c):
            for nei in adj[node]:
                if color[nei] == c:
                    return False
            return True
        def solve(node):
            if node == n:
                return True
            for c in range(m):
                if isSafe(node, c):
                    color[node] = c
                    if solve(node + 1):
                        return True
                    color[node] = -1
            return False
        return solve(0)
