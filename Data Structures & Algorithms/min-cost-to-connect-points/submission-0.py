class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        connected = set()
        heap = [(0, 0)]
        total_cost = 0

        while len(connected) < len(points):
            cost, point_index = heapq.heappop(heap)
            if point_index in connected:
                continue
            connected.add(point_index)
            total_cost += cost

            x1, y1 = points[point_index]
            for i, point in enumerate(points):
                if i in connected:
                    continue
                x2, y2 = point
                cost = abs(x2 - x1) + abs(y2 - y1)
                heapq.heappush(heap, (cost, i))
        return total_cost