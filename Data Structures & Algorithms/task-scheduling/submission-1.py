from collections import Counter, deque
import heapq
from typing import List


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)

        heap = [-cnt for cnt in count.values()]
        heapq.heapify(heap)
        cooling = deque()
        time = 0

        while heap or cooling:
            # Release any tasks whose cooldown has finished by `time`.
            while cooling and cooling[0][0] <= time:
                _, rem = cooling.popleft()
                heapq.heappush(heap, rem)

            if heap:
                val = heapq.heappop(heap)
                rem = val + 1  # negative counts move toward 0
                if rem < 0:
                    cooling.append((time + n + 1, rem))

            time += 1

        return time