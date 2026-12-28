class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # for i in range(len(nums) - 1):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]

        d = {}
        for i in range(len(nums)):
            d[nums[i]] = i

        for ind, i in enumerate(nums):
            if (target - i in nums) and (ind != d[target - i]):
                return [ind, d[target - i]]

            

        