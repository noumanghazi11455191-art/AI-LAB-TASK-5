graph = {
    '0': ['1', '2'],
    '1': ['0', '3', '4'],
    '2': ['0'],
    '3': ['1'],
    '4': ['2', '3']
}

def dfs_stack(graph, start):
    visited = set()
    stack = []
    stack.append(start)
    while stack:
        node = stack.pop()
        if node not in visited:
            print(node)
            visited.add(node)
            for neighbour in graph[node]:
                if neighbour not in visited:
                    stack.append(neighbour)

dfs_stack(graph, '0')

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def preorder(root):
    if root:
        print(root.data)
        preorder(root.left)
        preorder(root.right)

def inorder(root):
    if root:
        inorder(root.left)
        print(root.data)
        inorder(root.right)

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data)


root = Node('A')
root.left = Node('B')
root.right = Node('C')

print("Preorder:")
preorder(root)

print("Inorder:")
inorder(root)

print("Postorder:")
postorder(root)