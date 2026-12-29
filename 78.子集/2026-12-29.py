from typing import List
class Solution:
    def subsets_1(self,nums:List[int]) -> List[List[int]]:
        ans=[[]]
        for i in range(len(nums)):
            for j in range(len(ans)):
                ans.append(ans[j]+[nums[i]])
        return ans

    def subset_2(self,nums:List[int]) -> List[List[int]]:
        ans=[[]]
        path=[]
        def backtrack(start:int):
            for i in range(start,len(nums)):
                path.append(nums[i])
                ans.append(path.copy())

                backtrack(i+1)

                path.pop()

            return 

        backtrack(0)
        return ans