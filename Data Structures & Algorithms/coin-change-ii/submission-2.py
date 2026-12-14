class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        memo = {}  # Cache manuel : {(target, i): nombre_de_solutions}
        stack = [(amount, 0)]

        while stack:
            target, i = stack[-1]

            # 1. Si déjà en cache, on retire de la pile et on passe au suivant
            if (target, i) in memo:
                stack.pop()
                continue

            # 2. Cas de base
            if target == 0:
                memo[(target, i)] = 1
                stack.pop()
                continue

            # 3. Vérifier si tous les enfants sont déjà calculés
            enfants_manquants = []
            for j in range(i, n):
                if target - coins[j] >= 0:
                    enfant = (target - coins[j], j)
                    if enfant not in memo:
                        enfants_manquants.append(enfant)

            # 4. S'il manque des résultats, on les empile pour les calculer d'abord
            if enfants_manquants:
                stack.extend(enfants_manquants)
            else:
                # Tous les enfants sont dans memo : on calcule et on met en cache
                total = 0
                for j in range(i, n):
                    if target - coins[j] >= 0:
                        total += memo[(target - coins[j], j)]
                memo[(target, i)] = total
                stack.pop()

        return memo[(amount, 0)]
