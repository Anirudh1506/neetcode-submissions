class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            found_index = self.binary_search(numbers, i + 1, len(numbers) - 1, target - numbers[i])
            if found_index != -1:
                return [i+1, found_index+1]

        return [-1, -1]

    def binary_search(self, numbers: List[int], left: int, right: int, target: int) -> int:
        
        while left <= right:
            mid = (left + right) // 2
            if numbers[mid] == target:
                return mid
            elif numbers[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
