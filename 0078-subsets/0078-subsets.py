class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        a=[]
        for i in range(len(nums)+1):
            for v in combinations(nums,i):
                a.append(v)
        return a