class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        st = []
        n = len(nums)
        for i in range(2 * n - 1, -1, -1):
            idx = i % n
            v = nums[idx]
            if not st:
                if i < n:
                    nums[idx] = -1
                st.append(v)
            elif st[-1] <= v:
                while st and st[-1] <= v:
                    st.pop()
                if i < n:
                    if st:
                        nums[idx] = st[-1]
                    else:
                        nums[idx] = -1
                st.append(v)
            else:
                if i < n:
                    nums[idx] = st[-1]
                st.append(v)
        return nums