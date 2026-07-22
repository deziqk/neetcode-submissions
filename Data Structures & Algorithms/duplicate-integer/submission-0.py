class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        c=len(nums)
        d=len(set(nums))
        return c!=d