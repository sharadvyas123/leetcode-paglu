class Solution {
public:
    string resultingString(string s) {
        vector<char> stack;

        for(char ch : s){
            if(!stack.empty()){
                int diff = abs(int(stack.back()) - int(ch));

                if(diff == 1 || diff == 25){
                    stack.pop_back();
                    continue;
                }
            }
            stack.push_back(ch);

        }
        return string(stack.begin() , stack.end());
    }
};