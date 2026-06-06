class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        cur_sub = []
        n = len(nums)

        def backtrack(i, remain):
            if i >= n:
                return
            if remain < 0:
                return
            if remain == 0:
                res.append(cur_sub[:])
                return
            
            # Choose nothing
            backtrack(i+1, remain)

            # Choose to subtract nums[i]
            cur_sub.append(nums[i])
            backtrack(i, remain - nums[i])
            cur_sub.pop()

        backtrack(0, target)
        return res
