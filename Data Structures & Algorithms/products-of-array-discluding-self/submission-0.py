class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        p = 1
        d = {}
        for i in range(len(nums)-1, -1, -1):
            d[i] = p
            p *= nums[i]

        ls = []
        p = 1
        # print(d)
        for i in range(len(nums)):
            ls.append(p * d[i])
            p *= nums[i]

        return ls 

        