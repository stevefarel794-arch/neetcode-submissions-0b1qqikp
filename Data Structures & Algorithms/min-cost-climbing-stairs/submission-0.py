class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        b=len(cost)
        M=[-1 for i in range(b+1)]
        M[0]=0
        M[1]=0
        j=2
        while j<=b:
            M[j]=min(M[j-1]+cost[j-1], M[j-2]+cost[j-2])
            j+=1
        return M[b]
        