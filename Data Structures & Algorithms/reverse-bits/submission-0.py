class Solution:
    def reverseBits(self, n: int) -> int:
        r = 0

        for i in range(32):
            bit = 1 if n & (1 << i) else 0
            r = bit | r << 1
            # print(bit, bin(r)[2:], r)
        
        return r

        