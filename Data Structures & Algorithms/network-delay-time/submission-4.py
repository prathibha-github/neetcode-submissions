class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = [[] for _ in range(n+1)]
        for source, destination, travel_time in times:
            graph[source].append((destination, travel_time))

        arrival_times = [float("inf")] * (n+1)
        arrival_times[k] = 0
        heap = [(0, k)]
        while heap:
            arrival_time, node = heapq.heappop(heap)
            if arrival_time > arrival_times[node]:
                continue
            for neighbor, travel_time in graph[node]:
                candidate_time = arrival_time + travel_time
                if candidate_time < arrival_times[neighbor]:
                    arrival_times[neighbor] = candidate_time
                    heapq.heappush(heap, (candidate_time, neighbor))
        max_time = -1
        for i in range(1, n+1):
            if arrival_times[i] == float('inf'):
                return -1
            max_time = max(max_time, arrival_times[i])
        return max_time
            