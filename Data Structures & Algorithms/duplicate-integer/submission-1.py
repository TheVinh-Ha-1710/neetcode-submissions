class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        contains = set()

        for num in nums:
            if num not in contains:
                contains.add(num)
            else:
                return True
        
        return False