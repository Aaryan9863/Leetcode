class Solution {
public:
    vector<int> plusOne(vector<int>& digits) {
        int size=digits.size()-1;
        int carry=1;
        for(int i=size;i>=0;i--){
            if(digits[i]==9 && carry==1){
                digits[i]=0;
            }
            else{
                digits[i]+=1;
                carry=0;
                break;
            }
        }
        if(carry==1){
            digits.insert(digits.begin(), 1); 
            return digits;
        }
        else{
            return digits;
        }
    }
};