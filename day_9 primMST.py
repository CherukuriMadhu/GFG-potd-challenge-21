import heapq
class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)

        visited = [False] * n
        pq = [(0, 0)]  # (weight, node)

        mst_weight = 0

        while pq:
            wt, node = heapq.heappop(pq)

            if visited[node]:
                continue

            visited[node] = True
            mst_weight += wt

            for neighbor, weight in adj[node]:
                if not visited[neighbor]:
                    heapq.heappush(pq, (weight, neighbor))

        return mst_weight
