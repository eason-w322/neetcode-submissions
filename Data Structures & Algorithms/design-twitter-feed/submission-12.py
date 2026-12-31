
import heapq
class Twitter:

    def __init__(self):
        self.posts = {}
        self.following = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.posts:
            self.posts[userId] = deque()
        self.posts[userId].appendleft((-self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        Users = [u for u in self.following[userId]]
        Users.append(userId)
        Users_index = {u: 0 for u in Users}
        queue = []
        results = []
        for u in Users:
            if u in self.posts and self.posts[u]:
                time, post = self.posts[u][0]
                heapq.heappush(queue, (time, post, u))
                Users_index[u] += 1
        
        i = 10
        while queue and i > 0:
            time, post, u = heapq.heappop(queue)
            results.append(post)
            i-=1
            if self.posts[u]:
                if Users_index[u] < len(self.posts[u]):
                    time, post = self.posts[u][Users_index[u]]
                    Users_index[u] += 1
                    heapq.heappush(queue, (time, post, u))
        return results

                      
    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)


    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)



        
