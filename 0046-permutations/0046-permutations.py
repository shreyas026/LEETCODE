class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        arr=[]
        for v in permutations(nums,len(nums)):
            arr.append(v)
        return arr
            