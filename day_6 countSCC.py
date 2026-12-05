class Solution:
    def countSCC(self, adj):
        n = len(adj)
        visited = [False] * n
        stack = []

        # Step 1: DFS and store finishing order
        def dfs(node):
            visited[node] = True

            for nei in adj[node]:
                if not visited[nei]:
                    dfs(nei)

            stack.append(node)

        for i in range(n):
            if not visited[i]:
                dfs(i)

        # Step 2: Reverse the graph
        rev = [[] for _ in range(n)]

        for i in range(n):
            for j in adj[i]:
                rev[j].append(i)

        # Step 3: DFS on reversed graph
        visited = [False] * n
        count = 0

        def dfs2(node):
            visited[node] = True

            for nei in rev[node]:
                if not visited[nei]:
                    dfs2(nei)

        while stack:
            node = stack.pop()

            if not visited[node]:
                dfs2(node)
                count += 1

        return count
