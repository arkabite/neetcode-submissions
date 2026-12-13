class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        for i in range(len(nums)):
            nums[i]=-nums[i]
            
        self.nums=nums
        self.k=k

    def add(self, val: int) -> int:

        heapq.heapify(self.nums)
        heapq.heappush(self.nums,-val)
        res=0
        test=self.k
        li=[]
        while test:
            res=heapq.heappop(self.nums)
            test-=1
            li.append(res)
        
        for i in li:
            heapq.heappush(self.nums,i)
        
        return -res