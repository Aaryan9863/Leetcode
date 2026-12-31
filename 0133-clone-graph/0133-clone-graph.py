"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        clones={node:Node(node.val)}
        stack=[node]
        while stack:
            u=stack.pop()
            cu=clones[u]
            for v in u.neighbors:
                if v not in clones:
                    clones[v]=Node(v.val)
                    stack.append(v)
                cu.neighbors.append(clones[v])
        return clones[node]