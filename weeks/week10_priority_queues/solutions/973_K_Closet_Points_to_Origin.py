import heapq

class Solution(object):
    def kClosest(self, points, k):
        """
        :type points: List[List[int]]
        :type k: int
        :rtype: List[List[int]]
        """
        result = []

        for x, y in points:
            dis = x**2 + y**2
            if len(result) == k:
                heapq.heappushpop(result, (-dis, [x, y]))
            else:
                heapq.heappush(result, (-dis, [x, y]))
                
        return [point for _, point in result]