class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        cur_sub = []
        n = len(nums)
        
        def backtrack(i):
            if i >= n:
                res.append(cur_sub[:])
                return

            # Choose nothing
            backtrack(i+1)

            # Choose nums[i]
            cur_sub.append(nums[i])
            backtrack(i+1)
            cur_sub.pop()
        
        backtrack(0)
        return res