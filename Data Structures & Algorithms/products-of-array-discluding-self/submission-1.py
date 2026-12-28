class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        count_of_zero = nums.count(0)

        left_prod = []
        right_prod = []
        
        prod = 1
        for i in range(len(nums)):
            left_prod.append(prod)
            prod *= nums[i]

        prod = 1
        for i in range(len(nums) - 1, -1, -1):
            right_prod.append(prod)
            prod *= nums[i]
        right_prod = right_prod[::-1]

        # i remembered this before hand that in this question if im gonna
        # use prod of all and then divide by current number it gives
        # many issue when we have 0 encounbtererd

        final = []
        for i in range(len(nums)):
            final.append(left_prod[i] * right_prod[i])

        return final

            