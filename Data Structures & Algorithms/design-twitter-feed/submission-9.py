
import heapq
class Twitter:

    def __init__(self):
        self.posts = defaultdict(list)
        self.following = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts[userId].append((-self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        Users = [u for u in self.following[userId]]
        Users.append(userId)
        queue = []
        for u in Users:
            for post in self.posts[u]:
                queue.append(post)
        heapq.heapify(queue)
        i = 10
        results = []
        while queue and i > 0:
            time, post = heapq.heappop(queue)
            t = -time
            results.append(post)
            i-=1
        return results
                      
    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)


    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)



        
