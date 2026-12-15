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
nodes = []
class Solution:
    def getNodes(self, node):
        if node:
            nodes.append(node.val)
        
        if node.left: self.getNodes(node.left)
        if node.right: self.getNodes(node.right)
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        nodes.clear()
        self.getNodes(root)
        nodes.sort()
        return nodes[k-1]