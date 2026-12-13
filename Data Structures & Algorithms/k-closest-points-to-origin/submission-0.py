class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        M=[[points[i][0]**2 + points[i][1]**2, i] for i in range(len(points))]
        M.sort()
        res =[points[M[i][1]] for i in range(k)]
        return res