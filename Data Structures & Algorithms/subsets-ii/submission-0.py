class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        cur_sub = []

        def backtrack(i):
            res.append(cur_sub[:])

            for j in range(i, n):
                if j > i and nums[j] == nums[j-1]:
                    continue
                cur_sub.append(nums[j])
                backtrack(j+1)
                cur_sub.pop()
        
        nums.sort()
        backtrack(0)
        return res