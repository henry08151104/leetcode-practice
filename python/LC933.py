from collections import deque

class RecentCounter:
    def __init__(self):
        self.queue = deque()

    def ping(self, t: int) -> int:
        self.queue.append(t)
        while self.queue and t - self.queue[0] > 3000:
            self.queue.popleft()
        return len(self.queue)

if __name__ == "__main__":
    counter = RecentCounter()
    print(counter.ping(1))
    print(counter.ping(100))
    print(counter.ping(3001))
    print(counter.ping(3002))
