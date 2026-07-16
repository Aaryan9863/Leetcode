class Solution {
public:
    int lengthOfLastWord(string s) {
        int ans=0;
        int idx=s.size()-1;
        int b=0;
        while(idx>=0){
            if(b==0 && s[idx]!=' '){
                b=1;
                ans+=1;
            }
            else if (b==1 && s[idx]!=' '){
                ans+=1;
            }
            else{
                if(b==1){
                    break;
                }
            }
            idx-=1;
        }
        return ans;
    }
};