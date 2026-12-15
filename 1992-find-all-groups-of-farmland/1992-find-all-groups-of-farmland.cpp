class Solution {
public:
    vector<vector<int>> findFarmland(vector<vector<int>>& land) {
        vector<vector<int>>res;

        int m = land.size() , n = land[0].size();

        for(int r = 0 ; r < m ; r++){
            for(int c = 0 ; c < n ; c++){
                int r2 , c2;
                if(land[r][c] == 1 && (r == 0 || land[r-1][c] == 0) && (c == 0 || land[r][c-1] == 0)){
                    r2 = r;
                    c2 = c;
                    
                    while((r2 + 1 < m) && (land[r2 + 1][c] == 1)){
                        r2++;
                    }
                    while((c2 + 1 < n) && (land[r][c2 + 1] == 1)){
                        c2++;
                    }


                    res.push_back({r , c , r2 , c2});
                }
            }
        }

        return res;
    }
};