from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        p_nums = [0] * (n + 1)
        p_cost = [0] * (n + 1)
        for i in range(n):
            p_nums[i + 1] = p_nums[i] + nums[i]
            p_cost[i + 1] = p_cost[i] + cost[i]
            
        total_cost = p_cost[n]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for r in range(1, n + 1):
            curr_p_nums = p_nums[r]
            curr_p_cost = p_cost[r]
            for j in range(r):
                subarray_cost = curr_p_nums * (curr_p_cost - p_cost[j])
                k_contribution = k * (total_cost - p_cost[j])
                val = dp[j] + subarray_cost + k_contribution
                if val < dp[r]:
                    dp[r] = val
                    
        return dp[n]
