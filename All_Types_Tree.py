# Online Python compiler (interpreter)
# Write and run Python online using this editor.

class Tree:
  def __init__(self, data = 0):
    self.data = data
    self.left = None
    self.right = None

root = Tree(1)
root.left = Tree(2)
root.left.left = Tree(4)
root.left.right = Tree(5)
root.right = Tree(3)
root.right.right = Tree(6)

stack = []

def preorder(root):
  if root is None:
    return
  stack.append(root.data)
  preorder(root.left)
  preorder(root.right)


def inorder(root):
  if root is None:
    return
    
  inorder(root.left)
  stack.append(root.data)
  inorder(root.right)

def postorder(root):
  if root is None:
    return
    
  postorder(root.left)
  postorder(root.right)
  stack.append(root.data)

  
postorder(root)

print(stack)
