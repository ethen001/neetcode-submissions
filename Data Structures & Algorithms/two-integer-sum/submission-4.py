class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsMap = {}
        for index, num in enumerate(nums):
            b = target - num
            if b in numsMap:
                return [numsMap[b], index]
            else:
                numsMap[num] = index
        return []