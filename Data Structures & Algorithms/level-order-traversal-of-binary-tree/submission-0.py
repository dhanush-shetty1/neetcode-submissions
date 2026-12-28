# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        q=deque([root])
        ans=[]

        while q:
            t=[]
            for i in range(len(q)):
                e=q.popleft()
                t.append(e.val)

                if e.left:
                    q.append(e.left)
                if e.right:
                    q.append(e.right)
            ans.append(t)
        
        return ans

    



        