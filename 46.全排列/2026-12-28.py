class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        ans=list()
        path=list()
        record={}
        for num in nums:
            record[num]=False

        def backtrack():
            if len(path)==len(nums):
                ans.append(path.copy())
                return 
            for num in nums:
                if record[num]==True:
                    continue
                path.append(num)
                record[num]=True
            
                backtrack()

                path.pop()
                record[num]=False
        
        backtrack()
        return ans