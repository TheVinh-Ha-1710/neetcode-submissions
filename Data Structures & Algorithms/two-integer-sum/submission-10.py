class Solution:

    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = {}

        for i, num in enumerate(nums):
            remain = target - num

            if remain in indices:
                return [min(i, indices[remain]), max(i, indices[remain])]

            indices[num] = i
        
