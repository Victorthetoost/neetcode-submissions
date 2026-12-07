class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify_max(nums)
        n = 0
        while n < k-1:
            heapq.heappop_max(nums)
            n+=1
        return heapq.heappop_max(nums)