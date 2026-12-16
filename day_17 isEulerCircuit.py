
class Solution:
    def isEulerCircuit(self, adj):
        n = len(adj)
        odd = 0

        for i in range(n):
            if len(adj[i]) % 2 != 0:
                odd += 1

        # Check connectivity using BFS
        visited = [False] * n
        start = -1

        for i in range(n):
            if len(adj[i]) > 0:
                start = i
                break

        if start != -1:
            queue = [start]
            visited[start] = True

            while queue:
                node = queue.pop(0)

                for nei in adj[node]:
                    if not visited[nei]:
                        visited[nei] = True
                        queue.append(nei)

            for i in range(n):
                if len(adj[i]) > 0 and not visited[i]:
                    return 0

        if odd == 0:
            return 2
        elif odd == 2:
            return 1
        else:
            return 0
