class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        cur_sub = []
        n = len(candidates)

        def backtrack(i, remain):
            if remain == 0:
                res.append(cur_sub[:])
                return
            if remain < 0:
                return
            if i >= n:
                return         

            for j in range(i, n):
                # Skipping path, not choose
                if j > i and candidates[j] == candidates[j-1]:
                    continue

                # Choose path
                cur_sub.append(candidates[j])
                backtrack(j+1, remain - candidates[j])
                cur_sub.pop()            

        candidates.sort()
        backtrack(0, target)
        return res    