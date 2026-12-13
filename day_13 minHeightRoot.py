from collections import deque
class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        n = len(adj)
        if n <= 2:
            return list(range(n))
        degree = [len(adj[i]) for i in range(n)]
        q = deque()
        for i in range(n):
            if degree[i] == 1:
                q.append(i)
                
        remaining = n
        while remaining > 2:
            size = len(q)
            remaining -= size
            for _ in range(size):
                node = q.popleft()
                for nei in adj[node]:
                    degree[nei] -= 1
                    if degree[nei] == 1:
                        q.append(nei)


        return list(q)
