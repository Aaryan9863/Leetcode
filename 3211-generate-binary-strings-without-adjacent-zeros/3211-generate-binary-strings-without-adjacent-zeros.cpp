class Solution {
    void solve(vector<string>& ans, int n, string str) {
        if (str.size() == n) {
            ans.push_back(str);
            return;
        }
        solve(ans, n, str + '1');
        if (str.empty() || str.back() != '0') {
            solve(ans, n, str + '0');
        }
    }
public:
    vector<string> validStrings(int n) {
        vector<string> ans;
        solve(ans, n, "");
        return ans;
    }
};