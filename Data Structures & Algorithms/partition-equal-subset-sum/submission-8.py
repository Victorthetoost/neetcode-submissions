class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        ret = False
        total = sum(nums)
        if total %2 !=0:
            return False
        goal = total//2
        def back(i,summ):
            if summ == goal:
                return True
            ret = False
            for j in range(i, len(nums)):
                ret = ret or back(j+1,summ+nums[j])
                ret = ret or back(j+1,summ)
            return ret
        return back(0,0)
