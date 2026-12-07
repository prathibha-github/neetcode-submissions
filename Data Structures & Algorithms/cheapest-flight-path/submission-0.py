class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float("inf")] * n
        prices[src] = 0

        for _ in range(k+1):
            next_prices = prices.copy()
            for start, end, flight_price in flights:
                candidate = prices[start] + flight_price
                next_prices[end] = min(candidate, next_prices[end])
            prices = next_prices
        if prices[dst] == float("inf"):
            return -1
        return prices[dst]