class Solution:
    def All(self, k: int, piles: List[int], h: int) -> bool:
        time = 0
        for p in piles:
            time += (p + k - 1) // k   
        return time <= h

    def binary_search(self, left: int, right: int, piles: List[int], h: int) -> int:
        if left == right:
            return left
        m = ((left + right) // 2) + 1   
        a = self.All(m, piles, h)
        b = self.All(m - 1, piles, h)
        if a and not b:
            return m
        elif not a and not b:
            return self.binary_search(m + 1, right, piles, h)
        else:  
            return self.binary_search(left, m - 1, piles, h)

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = (sum(piles) + h - 1) // h
        right = max(piles)
        return self.binary_search(left, right, piles, h)