class MedianFinder:

    def __init__(self):
        self.small=[]
        self.large=[]

        heapq.heapify(self.small)
        heapq.heapify(self.large)

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small,-num)
        
        if self.large and self.small and (-self.small[0])>self.large[0]:
            val=-heapq.heappop(self.small)
            heapq.heappush(self.large,val)

        if (len(self.small)-len(self.large))>1 :
            val=-heapq.heappop(self.small)
            heapq.heappush(self.large,val)
        
        if (len(self.large)-len(self.small))>1:
            val=heapq.heappop(self.large)
            heapq.heappush(self.small,-val)
            
    def findMedian(self) -> float:
        n1=len(self.small)
        n2=len(self.large)

        if n1>n2:
            return -self.small[0]
        elif n2>n1:
            return self.large[0]
        else:
            return (-(self.small[0])+self.large[0])/2

        