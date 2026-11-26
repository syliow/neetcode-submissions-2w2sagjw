class Twitter:
    def __init__(self):
        self.count = 0
        self.followMap = defaultdict(set)  # (userId: set() -> followeeId)
        self.tweetMap = defaultdict(list)  # (userId: [tweetId, count])

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.count -= 1  # smaller = latest
        self.tweetMap[userId].append([tweetId, self.count])

    def getNewsFeed(self, userId: int) -> List[int]:
        minHeap = []
        # user should follow themselves
        self.followMap[userId].add(userId)
        # get user following list
        # get tweets from following list
        followList = self.followMap.get(userId)
        for followeeId in followList:
            if followeeId in self.followMap.get(userId):
                # get latest tweet
                index = len(self.tweetMap.get(followeeId)) - 1
                tweetId, timestamp = self.tweetMap.get(followeeId)[index]
                heapq.heappush(
                    minHeap, [timestamp, tweetId, followeeId, index]
                )  # sort by timestamp
        res = []
        while minHeap and len(res) < 10:
            timestamp, tweetId, followeeId, index = heapq.heappop(minHeap)
            res.append(tweetId)

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
