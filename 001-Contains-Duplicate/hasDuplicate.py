class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        unique = {}
        for num in nums:
            if unique.get(num):
                return True
            else:
                unique[num] = 1
            return False
