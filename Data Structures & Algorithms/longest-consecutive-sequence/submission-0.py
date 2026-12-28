class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        heapq.heapify(nums)
        count = 1 
        mx = 0
        start= True

        while nums:
            if start:
                ele = heapq.heappop(nums)
                count = 1
                start = False
            
            else:
                ele = heapq.heappop(nums)
                if not ele == prev:
                    if ele == prev + 1:
                        count += 1
                    else:
                        count = 1

            # print(ele, count)
            mx = max(mx, count)
            prev = ele

        return mx



        