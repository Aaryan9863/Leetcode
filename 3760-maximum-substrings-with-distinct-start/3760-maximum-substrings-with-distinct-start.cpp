class Solution {
public:
    int maxDistinct(string s) {
        set<char> st;
        for(char i:s){
            st.insert(i);
        }
        return st.size();
    }
};