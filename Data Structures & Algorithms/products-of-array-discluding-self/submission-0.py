class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [1] * n

        left = 1  # Calculate left branch in output
        for i in range(n):  # Traverse from the left
            output[i] = left
            left *= nums[i]

        right = 1  # Calculate right branch in output
        for i in range(n-1,-1,-1):  # Traverse from the right
            output[i] *= right
            right *= nums[i]

        return output


        


