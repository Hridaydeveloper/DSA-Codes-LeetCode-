class tree:
  def __init__(self, val = 0):
    self.left = None
    self.right = None
    self.val = val

def BinaryTree(nodes):
  i = 0

  def build():
    nonlocal i

    #Base case
    if i >= len(nodes) or nodes[i] == -1:
      i += 1
      return None

    node = tree(nodes[i])
    i += 1
    
    #Recursively build the left and right subtrees
    node.left = build()
    node.right = build()
    return node

  return build()
  

nodes = [1,2,4,-1,-1,5,-1,-1,3,-1,6,-1,-1]
root = BinaryTree(nodes)
print(root.val)
