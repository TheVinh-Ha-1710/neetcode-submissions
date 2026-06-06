class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        cur_sub = []
        n = len(nums)
        used = [False] * n

        def permutation(i):
            if len(cur_sub) == n:
                res.append(cur_sub[:])
                return
            if i >= n:
                return

            for j in range(n):
                if used[j] == False:
                    cur_sub.append(nums[j])
                    used[j] = True
                    permutation(i+1)
                    cur_sub.pop()
                    used[j] = False

        permutation(0)
        return res    
