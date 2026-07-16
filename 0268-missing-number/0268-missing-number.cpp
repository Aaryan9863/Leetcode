class Solution {
public:
    int missingNumber(vector<int>& nums) {
      int sum=0;
      int size=nums.size();
      int i=0;
      while (i<size){
        sum+=nums[i];
        i+=1;
      }
      return size*(size+1)/2 - sum; 
    }
};