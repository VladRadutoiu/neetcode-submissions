import heapq

class User:
    def __init__(self, user = None):
        self.user = user
        self.following = []
        self.posts = []

class Twitter:

    def __init__(self):
        self.users = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.users:
            self.users[userId] = User(
                userId
            )
        self.users[userId].posts.append(tweetId)

    def getNewsFeed(self, userId: int) -> List[int]:
        if userId not in self.users:
            self.users[userId] = User(
                userId
            )
        
        posts = []

        for post in self.users[userId].posts:
            heapq.heappush(posts, -1 * post)

        for follow in self.users[userId].following:
            if follow in self.users:
                for post in self.users[follow].posts:
                    heapq.heappush(posts, -1 * post)

        k = 0
        feed = []
        while posts and k < 10:
            feed.append(-1 * heapq.heappop(posts))
            k+=1

        return feed

        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        if followerId not in self.users:
            self.users[followerId] = User(
                followerId
            )
        if followeeId in self.users[followerId].following:
            return
        self.users[followerId].following.append(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        if followerId not in self.users:
            self.users[followerId] = User(
                followerId
            )
        if followeeId not in self.users[followerId].following:
            return
        self.users[followerId].following.remove(followeeId)
        
