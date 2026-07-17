class Solution {
public:
    bool canJump(vector<int>& nums) {
        int size=nums.size();
        int r=0;
        for (int i=0;i<size;i++){
            if(r<i){
                return false;
            }
            r=std::max(r,i+nums[i]);
        }
        return true; 
    }
};