from collections import defaultdict
from heapq import heappush_max, heappop_max
class Twitter:

    def __init__(self):
        self.following = defaultdict(set)
        self.posts = defaultdict(list) # User Id -> (timestamp, tweetId)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> list[int]:
        # Get all the following userId including itself and their posts. Then only show the top 10
        followings = self.following[userId]
        posts = []
        for post in self.posts[userId]:
            heappush_max(posts, post)
        for following in followings:
            for post in self.posts[following]:
                heappush_max(posts, post)
        # print(posts)
        res = []
        for i in range(10):
            if posts:
                timestamp, tweetId = heappop_max(posts)
                res.append(tweetId)
            else:
                break
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followeeId != followerId: 
            self.following[followerId].add(followeeId)
        self.time += 1

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
        self.time += 1


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)