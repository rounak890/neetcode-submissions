class Solution:
    def find_ones(self, n):
        res = 0
        while n:
            n &= n-1
            res += 1

        return res

    def countBits(self, n: int) -> List[int]:
        ans = []
        for i in range(n+1):
            ans.append(self.find_ones(i))
        
        return ans

        