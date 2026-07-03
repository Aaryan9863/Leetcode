class Solution:
    def intersectionSizeTwo(self, intervals: List[List[int]]) -> int:
        #Must Redo (Testcase 116 is Important)
        intervals.sort(key = lambda x:(x[1],-x[0]))
        nums = []
        ans = 0
        for i in intervals:
            start = i[0]
            end = i[1]
            count = 0
            for j in range(len(nums)):
                if nums[j]>=start and nums[j]<=end:
                    count +=1
                    if count==2:
                        break
            if count ==0:
                nums.append(end-1)
                nums.append(end)
                ans +=2
            elif count ==1:
                nums.append(end)
                ans +=1
        return ans
                    

            