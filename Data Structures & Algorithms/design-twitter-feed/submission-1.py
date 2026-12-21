class Twitter:

    def __init__(self):
        self.data=defaultdict(list)
        self.follows=defaultdict(set)
        self.time=0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time+=1
        self.data[userId].append((-self.time,tweetId))
        self.follows[userId].add(userId)

    def getNewsFeed(self, userId: int) -> List[int]:
        self.time+=1
        heap=[]
        res=[]
        for i in self.follows[userId]:
            heap+=self.data[i]
        
        heapq.heapify(heap)
        i=0
        while i<10 and heap:
            _,postId=heapq.heappop(heap)
            res.append(postId)
            i+=1
        
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.time+=1         
        self.follows[followerId].add(followeeId)   

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.time+=1    
        if followerId!=followeeId:
            self.follows[followerId].discard(followeeId)

