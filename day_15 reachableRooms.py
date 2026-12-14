class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:

        adj = [[] for _ in range(n)]
        rev = [[] for _ in range(n)]

        for u, v in gates:
            u -= 1
            v -= 1
            adj[u].append(v)
            rev[v].append(u)

        visited = [False] * n
        order = []

        def dfs(u):
            visited[u] = True

            for v in adj[u]:
                if not visited[v]:
                    dfs(v)

            order.append(u)

        for i in range(n):
            if not visited[i]:
                dfs(i)

        visited = [False] * n
        components = []

        def dfs_reverse(u, component):
            visited[u] = True
            component.append(u)

            for v in rev[u]:
                if not visited[v]:
                    dfs_reverse(v, component)

        for u in reversed(order):
            if not visited[u]:
                component = []
                dfs_reverse(u, component)
                components.append(component)

        # Find sink SCCs
        outdegree = [False] * len(components)
        component_id = [0] * n

        for i, component in enumerate(components):
            for u in component:
                component_id[u] = i

        for u in range(n):
            for v in adj[u]:
                if component_id[u] != component_id[v]:
                    outdegree[component_id[u]] = True

        sink_components = [
            i for i in range(len(components))
            if not outdegree[i]
        ]

        if len(sink_components) != 1:
            return 0

        return len(components[sink_components[0]])
