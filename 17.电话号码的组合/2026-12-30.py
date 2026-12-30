from typing import List
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        n2c = {
            '2':['a','b','c'],
            '3':['d','e','f'],
            '4':['g','h','i'],
            '5':['j','k','l'],
            '6':['m','n','o'],
            '7':['p','q','r','s'],
            '8':['t','u','v'],
            '9':['w','x','y','z']
        }
        ans=[]
        path=[]
        def backtrack(index:int):
            if index==len(digits):
                ans.append(''.join(path))
                return 
            else:
                digit=digits[index]
                for char in n2c[digit]:
                    path.append(char)
                    backtrack(index+1)
                    path.pop()
        
        backtrack(0)
        return ans