class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        u=sorted(nums)
        kn=k*-1
        return(u[kn])