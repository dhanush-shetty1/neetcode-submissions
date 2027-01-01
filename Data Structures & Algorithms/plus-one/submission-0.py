class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        num=0
        ans=[]

        for digit in digits:
            num=num*10 +digit
        num+=1
        for ch in str(num):
            ans.append(int(ch))

        
        return ans

        