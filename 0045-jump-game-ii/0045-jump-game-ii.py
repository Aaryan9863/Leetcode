class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        ce = 0
        cf = 0
        for i in range(len(nums) - 1):
            cf = max(cf, i + nums[i])
            if i == ce:
                jumps += 1
                ce = cf
        return jumps
