class Twitter:

    def __init__(self):
        # Use tweetid, userid tuple
        # Use max heap, so multiply by -1
        self.heap = []

        # Use hashmap of hashsets for follower list
        self.followers = {}

        # This is a bad problem
        # The problem is shown as if the id is incremental, but technically they are not
        # incremental, so we need a separate counter
        self.tweetCounter = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        heapq.heappush(self.heap, (-1 * self.tweetCounter, tweetId, userId))

        # Every time we post, we must implement counter by 1
        self.tweetCounter += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        feed = []
        temp = []
        while self.heap and len(feed) < 10:
            tweet = heapq.heappop(self.heap)
            _, tweetId, tweetUserId = -1 * tweet[0], tweet[1], tweet[2]

            # Valid for their own tweets or for followers' tweets
            if tweetUserId == userId or tweetUserId in self.followers.get(userId, {}):
                feed.append(tweetId)
            
            # Now save so we can readd later
            temp.append(tweet)

        # Finally, readd items and return result
        for tweet in temp:
            heapq.heappush(self.heap, tweet)
        
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followers.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # Not in problem description, but apparently unfollowed may be called
        # even if item is not in followers
        if followeeId in self.followers.get(followerId, {}):
            self.followers[followerId].remove(followeeId)
        
