class Solution:
  def countSpecialIntegers(self, nums: list[int]) -> int:
    seen=set()
    multi_block=set()
    for i in range(len(nums)):
      if i==0 or nums[i]!=nums[i-1]:
        if nums[i] in seen:
          multi_block.add(nums[i])
        seen.add(nums[i])
    return len(seen) - len(multi_block)