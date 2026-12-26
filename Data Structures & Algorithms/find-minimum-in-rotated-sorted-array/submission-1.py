class Solution:
    def findMin(self, nums: List[int]) -> int:
        hashmap=defaultdict(int)

        for i in range(len(nums)):
            hashmap[nums[i]]=i
        
        ans=float('inf')

        for a in hashmap:
            ans=min(ans,a)
        return ans


        