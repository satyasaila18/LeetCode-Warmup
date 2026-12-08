class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        mini, miniInd = 2**31 - 1, 0
        preSum = 0
        postSum = sum(nums)                
        for i in range(n):
            preSum += nums[i]               
            postSum -= nums[i]              
            rightAvg = 0 if i == n - 1 else postSum // (n - 1 - i)   
            avgDiff = abs(preSum // (i + 1) - rightAvg)
            if avgDiff < mini:              
                mini = avgDiff
                miniInd = i
        return miniInd