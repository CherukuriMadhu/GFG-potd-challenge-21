class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        V = len(adj)
        ans = [set() for _ in range(V)]

        def dfs(node, src):
            for nei in adj[node]:
                if src not in ans[nei]:
                    ans[nei].add(src)
                    dfs(nei, src)

        for i in range(V):
            dfs(i, i)

        return [sorted(x) for x in ans]
