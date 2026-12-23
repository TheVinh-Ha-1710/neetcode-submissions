class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        unique = set(nums)

        if len(unique) < len(nums):
            return True

        return False

    # def hasDuplicate(self, nums: List[int]) -> bool:
    #     seen = set()

    #     for num in nums:
    #         if num not in seen:
    #             seen.add(num)
    #         else:
    #             return True

    #     return False