class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))
        size = [1] * len(s)

        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a: int, b: int) -> None:
            root_a, root_b = find(a), find(b)
            if root_a == root_b:
                return
            if size[root_a] < size[root_b]:
                root_a, root_b = root_b, root_a
            parent[root_b] = root_a
            size[root_a] += size[root_b]

        for a, b in pairs:
            union(a, b)

        components: dict[int, list[int]] = {}
        for i, char in enumerate(s):
            components.setdefault(find(i), []).append(i)

        result = list(s)
        for indices in components.values():
            chars = sorted(s[i] for i in indices)
            for i, char in zip(indices, chars):
                result[i] = char

        return "".join(result)