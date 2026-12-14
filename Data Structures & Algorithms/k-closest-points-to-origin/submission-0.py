class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h=[]
        res=[]
        D={}

        def dist(a,b):
            return (((a)**2)+((b)**2))**(1/2)

        for i in points:
            x=i[0]
            y=i[1]
            val=dist(x,y)
            h.append(val)
            D.setdefault(val,[]).append(i)

        heapq.heapify(h)
        while k:
            v=heapq.heappop(h)
            res.append(D[v][-1])
            D[v].pop()
            k=k-1
        
        return res
