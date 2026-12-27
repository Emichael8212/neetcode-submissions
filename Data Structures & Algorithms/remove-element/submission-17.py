class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        writer = 0
        reader = len(nums) - 1

        while writer <= reader:
            if nums[reader] == val:
                reader -= 1
            elif nums[reader] != val and nums[writer] == val:
                nums[writer], nums[reader] = nums[reader], nums[writer]
                writer += 1
                reader -= 1
            else:
                writer += 1
        return writer