
import heapq


class PriorityScheduler:
    def __init__(self):
        self.queue = []
        self.counter = 0

    def add_job(self, job, priority):
        heapq.heappush(
            self.queue,
            (-priority, self.counter, job)
        )
        self.counter += 1

    def release_job(self):
        if not self.queue:
            return None

        priority, _, job = heapq.heappop(self.queue)
        return job, -priority

    def run(self):
        released = []

        while self.queue:
            result = self.release_job()
            released.append(result)
            print("Released:", result)

        return released


if __name__ == "__main__":
    scheduler = PriorityScheduler()

    scheduler.add_job("Job A", 2)
    scheduler.add_job("Job B", 5)
    scheduler.add_job("Job C", 3)
    scheduler.add_job("Job D", 1)
    scheduler.add_job("Job E", 5)

    print("Release Order:")
    print(scheduler.run())

    empty = PriorityScheduler()
    print("Empty Scheduler:", empty.run())

    single = PriorityScheduler()
    single.add_job("Job X", 1)
    print("Single Job:", single.run())
