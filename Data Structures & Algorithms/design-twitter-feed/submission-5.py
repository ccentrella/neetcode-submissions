class Twitter:

    # To actually obtain the efficient solution, this is a VERY HARD problem
    # Even my first solution is arguably hard due to the edge cases and amount of code

    # Main technique for efficent solution is to construct a heap dynamically during post retrieval, instead of using one heap or several heaps when posting
    # Although, we could use several heaps when posting combined with this approach

    def __init__(self):
        # Use default dicts, because there are way too many edge cases otherwise
        # Use list of posts for each user, and construct dynamically
        # Use hashmap of hashsets for follower list
        self.posts = defaultdict(list)
        self.followers = defaultdict(set)

        # This is a bad problem
        # The problem is shown as if the id is incremental, but technically they are not
        # incremental, so we need a separate counter
        self.tweetCounter = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts[userId].append((self.tweetCounter, tweetId))

        # Our counter is always updated by one
        self.tweetCounter += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        # Ensure our own posts are included
        self.followers[userId].add(userId)

        # Construct heap dynamically using each of the followers
        heap = []
        for follower in self.followers[userId]:
            index = len(self.posts[follower]) - 1
            if index >= 0:
                countId, tweetId = self.posts[follower][index]
                heap.append((-1 * countId, tweetId, follower, index - 1))

        # Now retrieve items from heap
        # If one user has multiple, we add next item
        feed = []
        heapq.heapify(heap)
        while heap and len(feed) < 10:
            _, tweetId, follower, index = heapq.heappop(heap)

            # This is the most recent, since heap contains most recent of all followers
            feed.append(tweetId)

            # Now add next post for follower, which may be the next recent
            if index >= 0:
                countId, tweetId = self.posts[follower][index]
                heapq.heappush(heap, (-1 * countId, tweetId, follower, index - 1))
        
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followers[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # Not in problem description, but apparently unfollowed may be called
        # even if item is not in followers
        if followeeId in self.followers[followerId]:
            self.followers[followerId].remove(followeeId)
        
