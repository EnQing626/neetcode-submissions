class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        maxHeap=[]
        for i in range(len(nums)):
            heapq.heappush(maxHeap, -nums[i])
        while k-1>0:
            heapq.heappop(maxHeap)
            k-=1
        return -maxHeap[0]