from typing import List
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        path=[]
        ans=[]
        def backtrack(start:int,remain:int):
            if remain == 0:
                ans.append(path.copy())
                return 
            if remain<0:
                return 
            else:
                for i in range(start,len(candidates)):
                    path.append(candidates[i])
                    remain-=candidates[i]
                    backtrack(i,remain)
                    remain+=candidates[i]
                    path.pop()
        
        backtrack(0,target)
        return ans
