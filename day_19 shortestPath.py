
import heapq

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:

        n = len(adj)

        def dijkstra(start):
            dist = [float('inf')] * n
            dist[start - 1] = 0

            pq = [(0, start - 1)]

            while pq:
                d, u = heapq.heappop(pq)

                if d != dist[u]:
                    continue

                for v, w in adj[u]:
                    v -= 1
                    nd = d + w

                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))

            return dist

        # Shortest distances from source
        dist_src = dijkstra(src)

        # Shortest distances from destination
        dist_dest = dijkstra(dest)

        target = dist_src[dest - 1]

        if target == float('inf'):
            return [-1]

        # Reconstruct lexicographically smallest path
        path = [src]
        u = src - 1

        while u != dest - 1:

            candidates = []

            for v, w in adj[u]:
                vi = v - 1

                if dist_src[u] + w + dist_dest[vi] == target:
                    candidates.append(v)

            if not candidates:
                return [-1]

            next_node = min(candidates)

            path.append(next_node)
            u = next_node - 1

        return path
