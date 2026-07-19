class Solution {
public:
    vector<int> countBits(int n) {
        vector<int> ans(n + 1);
        int bits=0;
        int num=0;
        for(int i=0;i<=n;i++){
            bits=0;
            num=i;
            while(num!=0){
                num=num & (num-1);
                bits+=1;
            }
            ans[i]=bits;
        }
        return ans;
    }
};