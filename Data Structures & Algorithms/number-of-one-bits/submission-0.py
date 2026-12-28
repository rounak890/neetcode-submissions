class Solution:
    def hammingWeight(self, n: int) -> int:
        tp = bin(n)[2:]

        c = 0
        for i in tp:
            if i == "1":
                c += 1
        
        return c