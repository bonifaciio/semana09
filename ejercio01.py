
class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def preorder(node, out=None):
    
    if out is None: out = []
    if node:
        out.append(node.value)
        preorder(node.left, out)
        preorder(node.right, out)
    return out

def inorder(node, out=None):

    if out is None: out = []
    if node:
        inorder(node.left, out)
        out.append(node.value)
        inorder(node.right, out)
    return out

def postorder(node, out=None):
    if out is None: out = []
    if node:
        postorder(node.left, out)
        postorder(node.right, out)
        out.append(node.value)
    return out

# ------------------------------
# ÁRBOL 1
# ------------------------------
#           1
#         /   \
#        2     3
#       / \   / \
#      4  5  6   7

root1 = Node(1,
            Node(2, Node(4), Node(5)),
            Node(3, Node(6), Node(7)))

print("=== ÁRBOL 1 ===")
print("Preorden (DLR): ", preorder(root1))
print("Inorden  (LDR): ", inorder(root1))
print("Postorden(LRD): ", postorder(root1))
print()

# ------------------------------
# ÁRBOL 2
# ------------------------------
#           10
#          /   \
#         5     15
#          \      \
#           7      20
#            \
#             9

root2 = Node(10,
            Node(5, None, Node(7, None, Node(9))),
            Node(15, None, Node(20)))

print("=== ÁRBOL 2 ===")
print("Preorden (DLR): ", preorder(root2))
print("Inorden  (LDR): ", inorder(root2))
print("Postorden(LRD): ", postorder(root2))
