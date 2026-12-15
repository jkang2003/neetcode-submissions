# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
"""
dumb way is to get all elements out of the tree and append it to a list
sort the list then return k-1 index
"""

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        nodes = []

        def getNodes(node):
            if node:
                nodes.append(node.val)
            
            if node.left: getNodes(node.left)
            if node.right: getNodes(node.right)

        getNodes(root)
        nodes.sort()
        return nodes[k-1]