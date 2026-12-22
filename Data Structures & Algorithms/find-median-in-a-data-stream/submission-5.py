class MedianFinder:

    def __init__(self):
        self.data=[]

    def addNum(self, num: int) -> None:
        self.data.append(num)
        self.data.sort()

    def findMedian(self) -> float:
        n=len(self.data)
        if n%2==0:
            pos=n//2-1
            val1=self.data[pos]
            val2=self.data[pos+1]
            mean=(val1+val2)/2
            return mean
        else:
            return self.data[n//2]       