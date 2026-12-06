# Online Python compiler (interpreter)
# Write and run Python online using this editor.

from collections import deque
class Tree(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


root = Tree(3)
root.left = Tree(9)
root.left.left = Tree(2)
root.left.right = Tree(10)
root.right = Tree(20)
root.right.left = Tree(15)
root.right.right = Tree(7)

def sum_node(root):
  if root is None:
    return 0

  return root.val + sum_node(root.left) + sum_node(root.right)

print(sum_node(root))
