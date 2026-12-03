from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # Give every ungrouped item its own group.
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        group_count = group_id
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(group_count)]
        item_indegree = [0] * n
        group_indegree = [0] * group_count

        for item in range(n):
            for before in beforeItems[item]:
                item_graph[before].append(item)
                item_indegree[item] += 1

                # Dependencies across groups also constrain group order.
                if group[before] != group[item]:
                    group_graph[group[before]].append(group[item])
                    group_indegree[group[item]] += 1

        def topological_order(graph: list[list[int]], indegree: list[int]) -> list[int]:
            queue = deque(i for i, degree in enumerate(indegree) if degree == 0)
            order = []

            while queue:
                node = queue.popleft()
                order.append(node)
                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return order if len(order) == len(graph) else []

        item_order = topological_order(item_graph, item_indegree)
        group_order = topological_order(group_graph, group_indegree)

        if not item_order or not group_order:
            return []

        items_by_group = [[] for _ in range(group_count)]
        for item in item_order:
            items_by_group[group[item]].append(item)

        return [
            item
            for group in group_order
            for item in items_by_group[group]
        ]