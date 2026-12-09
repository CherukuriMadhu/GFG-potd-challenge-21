
import heapq

class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        ans = float('inf')

        for u in range(n):
            for v, w in adj[u]:

                # Find shortest path from u to v
                # while excluding the direct edge (u, v)
                dist = [float('inf')] * n
                dist[u] = 0

                pq = [(0, u)]

                while pq:
                    d, node = heapq.heappop(pq)

                    if d > dist[node]:
                        continue

                    for nei, wt in adj[node]:

                        # Skip the selected edge
                        if (node == u and nei == v and wt == w):
                            continue
                        if (node == v and nei == u and wt == w):
                            continue

                        nd = d + wt

                        if nd < dist[nei]:
                            dist[nei] = nd
                            heapq.heappush(pq, (nd, nei))

                ans = min(ans, dist[v] + w)

        return ans
