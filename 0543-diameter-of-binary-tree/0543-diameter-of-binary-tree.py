class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter=0
        def solve(root):
            if root==None:
                return 0
            lft_height=solve(root.left)
            rit_height=solve(root.right)
            self.diameter=max(self.diameter,lft_height+rit_height)
            return 1+max(lft_height,rit_height)
        solve(root)
        return self.diameter