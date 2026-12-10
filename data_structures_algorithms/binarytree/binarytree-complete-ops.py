#!/usr/bin/python
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None

    # 1. Insert a node (Level Order)
    def insert(self, data):
        new_node = Node(data)

        if self.root is None:
            self.root = new_node
            return

        queue = [self.root]

        while queue:
            current = queue.pop(0)

            if current.left is None:
                current.left = new_node
                return
            else:
                queue.append(current.left)

            if current.right is None:
                current.right = new_node
                return
            else:
                queue.append(current.right)

    # 2. Search for a node
    def search(self, data):
        if self.root is None:
            return False

        queue = [self.root]

        while queue:
            current = queue.pop(0)

            if current.data == data:
                return True

            if current.left:
                queue.append(current.left)

            if current.right:
                queue.append(current.right)

        return False

    # 3. Inorder Traversal (Left, Root, Right)
    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node.data, end=" ")
            self.inorder(node.right)

    # 4. Preorder Traversal (Root, Left, Right)
    def preorder(self, node):
        if node:
            print(node.data, end=" ")
            self.preorder(node.left)
            self.preorder(node.right)

    # 5. Postorder Traversal (Left, Right, Root)
    def postorder(self, node):
        if node:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.data, end=" ")

    # 6. Level Order Traversal
    def level_order(self):
        if self.root is None:
            return

        queue = [self.root]

        while queue:
            current = queue.pop(0)
            print(current.data, end=" ")

            if current.left:
                queue.append(current.left)

            if current.right:
                queue.append(current.right)

    # 7. Find Height of Tree
    def height(self, node):
        if node is None:
            return 0

        left_height = self.height(node.left)
        right_height = self.height(node.right)

        return 1 + max(left_height, right_height)

    # 8. Count Total Nodes
    def count_nodes(self, node):
        if node is None:
            return 0

        return (1 + self.count_nodes(node.left)
                  + self.count_nodes(node.right))

    # 9. Count Leaf Nodes
    def count_leaf_nodes(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (self.count_leaf_nodes(node.left)
                + self.count_leaf_nodes(node.right))

    # 10. Count Internal Nodes
    def count_internal_nodes(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 0

        return (1 + self.count_internal_nodes(node.left)
                  + self.count_internal_nodes(node.right))

    # 11. Find Minimum Value
    def find_min(self, node):
        if node is None:
            return None

        minimum = node.data

        left_min = self.find_min(node.left)
        right_min = self.find_min(node.right)

        if left_min is not None:
            minimum = min(minimum, left_min)

        if right_min is not None:
            minimum = min(minimum, right_min)

        return minimum

    # 12. Find Maximum Value
    def find_max(self, node):
        if node is None:
            return None

        maximum = node.data

        left_max = self.find_max(node.left)
        right_max = self.find_max(node.right)

        if left_max is not None:
            maximum = max(maximum, left_max)

        if right_max is not None:
            maximum = max(maximum, right_max)

        return maximum

    # 13. Delete a Node (Level Order)
    def delete(self, data):
        if self.root is None:
            return False

        queue = [self.root]
        target = None
        deepest = None
        parent = None

        while queue:
            current = queue.pop(0)

            if current.data == data:
                target = current

            if current.left:
                parent = current
                deepest = current.left
                queue.append(current.left)

            if current.right:
                parent = current
                deepest = current.right
                queue.append(current.right)

        if target is None:
            return False

        if deepest is None:
            self.root = None
            return True

        target.data = deepest.data

        if parent.left == deepest:
            parent.left = None
        else:
            parent.right = None

        return True

    # 14. Mirror the Binary Tree
    def mirror(self, node):
        if node:
            node.left, node.right = node.right, node.left

            self.mirror(node.left)
            self.mirror(node.right)

    # 15. Find Depth of a Node
    def find_depth(self, node, data, depth=0):
        if node is None:
            return -1

        if node.data == data:
            return depth

        left_depth = self.find_depth(node.left, data, depth + 1)

        if left_depth != -1:
            return left_depth

        return self.find_depth(node.right, data, depth + 1)

    # 16. Check if Tree is Empty
    def is_empty(self):
        return self.root is None

    # 17. Delete Entire Tree
    def clear(self):
        self.root = None

    # 18. Print Tree Structure
    def display(self, node, level=0):
        if node:
            self.display(node.right, level + 1)
            print("    " * level + str(node.data))
            self.display(node.left, level + 1)


# ==========================================
# MAIN PROGRAM
# ==========================================

tree = BinaryTree()

# Insert elements
tree.insert(10)
tree.insert(20)
tree.insert(30)
tree.insert(40)
tree.insert(50)
tree.insert(60)
tree.insert(70)

# Display tree
print("Binary Tree:")
tree.display(tree.root)

# Traversals
print("\nInorder:")
tree.inorder(tree.root)

print("\nPreorder:")
tree.preorder(tree.root)

print("\nPostorder:")
tree.postorder(tree.root)

print("\nLevel Order:")
tree.level_order()

# Search
print("\n\nSearch 40:", tree.search(40))
print("Search 100:", tree.search(100))

# Height
print("Height:", tree.height(tree.root))

# Count nodes
print("Total Nodes:", tree.count_nodes(tree.root))
print("Leaf Nodes:", tree.count_leaf_nodes(tree.root))
print("Internal Nodes:", tree.count_internal_nodes(tree.root))

# Minimum and Maximum
print("Minimum:", tree.find_min(tree.root))
print("Maximum:", tree.find_max(tree.root))

# Find depth
print("Depth of 50:", tree.find_depth(tree.root, 50))

# Delete
tree.delete(30)
print("\nAfter deleting 30:")
tree.level_order()

# Mirror
tree.mirror(tree.root)
print("\n\nAfter mirroring:")
tree.level_order()

# Check empty
print("\n\nIs Empty:", tree.is_empty())

# Clear tree
tree.clear()
print("After clearing:", tree.is_empty())
