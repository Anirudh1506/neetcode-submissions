class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        values_dict = {}
        for i,num in enumerate(nums):
            remaining = target - num
            if remaining in values_dict:
                return [values_dict[remaining], i]
            else:
                values_dict[num] = i
        return [-1, -1]