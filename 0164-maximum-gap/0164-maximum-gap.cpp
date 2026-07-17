class Solution {
public:
    int maximumGap(vector<int>& nums) {
        sort(nums.begin(),nums.end());
        int r=0;
        int size=nums.size();
        for(int i=0;i<size-1;i++){
            r=max(r,nums[i+1]-nums[i]);
        }
        return r;
    }
};