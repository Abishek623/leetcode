class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        adj = [[] for _ in range(n)]
        for (a, b), p in zip(edges, succProb):
            adj[a].append((b, p))
            adj[b].append((a, p))
        best = [0.0] * n
        best[start_node] = 1.0
        heap = [(-1.0, start_node)]
        while heap:
            p, node = heapq.heappop(heap)
            p = -p
            if node == end_node:
                return p
            if p < best[node]:
                continue
            for nxt, q in adj[node]:
                if p * q > best[nxt]:
                    best[nxt] = p * q
                    heapq.heappush(heap, (-best[nxt], nxt))
        return 0.0