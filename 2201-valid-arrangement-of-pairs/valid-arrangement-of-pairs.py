from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)

        for start, end in pairs:
            graph[start].append(end)
            degree[start] += 1
            degree[end] -= 1

        # Start at the node with one extra outgoing edge.
        start_node = pairs[0][0]
        for node, diff in degree.items():
            if diff == 1:
                start_node = node
                break

        # Hierholzer's algorithm: consume edges, then reverse the path.
        stack = [start_node]
        path = []

        while stack:
            node = stack[-1]
            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]