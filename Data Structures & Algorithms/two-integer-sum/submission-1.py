class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        curr_i = 0
        while curr_i != len(nums):
            for num_i in range(curr_i + 1, len(nums)):
                if (nums[curr_i] + nums[num_i]) == target:
                    return [curr_i, num_i]
            curr_i += 1