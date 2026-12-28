class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        def fd(n , ls):
            for ind, i in enumerate(ls):
                if i == n:
                    return ind

            return -1
        
        for ind, i in enumerate(numbers):
            find = target - i
            c = fd(find, numbers[ind+1:])
            if c != -1:
                return [1+ind, 1+c+ind+1]

        