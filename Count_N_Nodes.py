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

def count(root):
  if root is None:
    return 0

  return 1 + count(root.left) + count(root.right)

print(count(root))
