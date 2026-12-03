from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        q = deque()   # indices; their values are decreasing
        result = []

        for right, num in enumerate(nums):
            # smaller or equal values can never be the max again
            while q and nums[q[-1]] <= num:
                q.pop()
            q.append(right)

            # drop the front if it has left the window
            if q[0] <= right - k:
                q.popleft()

            # record once the first full window is formed
            if right >= k - 1:
                result.append(nums[q[0]])

        return result