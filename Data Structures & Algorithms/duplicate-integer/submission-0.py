class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = []
        is_dupe = False
        for item in nums:
            if item in seen:
                is_dupe = True
            else:
                seen.append(item)
        return is_dupe