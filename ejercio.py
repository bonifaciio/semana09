

from collections import deque

class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


# ----------------------------------------
# RECORRIDOS RECURSIVOS
# ----------------------------------------
def preorder(node):
  
    if not node:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def inorder(node):

    if not node:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def postorder(node):

    if not node:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]


# ----------------------------------------
# BÚSQUEDA EN EL ÁRBOL
# ----------------------------------------
def buscar(node, valor):

    if node is None:
        return False
    if node.value == valor:
        return True
    return buscar(node.left, valor) or buscar(node.right, valor)


# ----------------------------------------
# FUNCIONES RECURSIVAS
# ----------------------------------------
def height(node):
  
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def count_leaves(node):
   
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return 1
    return count_leaves(node.left) + count_leaves(node.right)


def count_single_child(node):
   
    if node is None:
        return 0
    count = 0
    if (node.left and not node.right) or (node.right and not node.left):
        count = 1
    return count + count_single_child(node.left) + count_single_child(node.right)


# ----------------------------------------
# BFS (AMPLITUD)
# ----------------------------------------
def FindParItem(root):
  
    if root is None:
        return 0
    queue = deque([root])
    count = 0
    while queue:
        node = queue.popleft()
        if node.value % 2 == 0:
            count += 1
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return count


def FindImparItem(root):
  
    if root is None:
        return 0
    queue = deque([root])
    count = 0
    while queue:
        node = queue.popleft()
        if node.value % 2 != 0:
            count += 1
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return count


def GetSumaPares(root):
   
    if root is None:
        return 0
    queue = deque([root])
    total = 0
    while queue:
        node = queue.popleft()
        if node.value % 2 == 0:
            total += node.value
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return total


# ----------------------------------------
# CASO DE PRUEBA
# ----------------------------------------
#           8
#         /   \
#        3     10
#       / \      \
#      1   6      14
#         / \     /
#        4   7   13

root = Node(8,
            Node(3,
                 Node(1),
                 Node(6, Node(4), Node(7))),
            Node(10, None, Node(14, Node(13))))

print("=== RECORRIDOS ===")
print("Preorden :", preorder(root))
print("Inorden  :", inorder(root))
print("Postorden:", postorder(root))
print()

print("=== FUNCIONES RECURSIVAS ===")
print("Altura del árbol:", height(root))
print("Cantidad de hojas:", count_leaves(root))
print("Nodos con un solo hijo:", count_single_child(root))
print()

print("=== BFS (AMPLITUD) ===")
print("Cantidad de números pares:", FindParItem(root))
print("Cantidad de números impares:", FindImparItem(root))
print("Suma de números pares:", GetSumaPares(root))
print()

print("=== BÚSQUEDA ===")
print("¿Existe el número 6?:", buscar(root, 6))
print("¿Existe el número 9?:", buscar(root, 9))
