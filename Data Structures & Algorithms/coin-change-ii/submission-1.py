from functools import cache

class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)

        @cache
        def backtrack(target, i):
            if target == 0:
                return 1
            
            total = 0
            for j in range(i, n):
                if target - coins[j] >= 0:
                    total += backtrack(target - coins[j], j)
            return total

        return backtrack(amount, 0)
