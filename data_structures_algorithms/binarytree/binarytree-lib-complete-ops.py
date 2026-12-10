#!/usr/bin/python

from collections import deque

# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:

    def __init__(self):
        self.root = None

    # 1. Insert node (Level Order)
    def insert(self, data):
        new_node = Node(data)

        if self.root is None:
            self.root = new_node
            return

        q = deque([self.root])

        while q:
            temp = q.popleft()

            if temp.left is None:
                temp.left = new_node
                return
            else:
                q.append(temp.left)

            if temp.right is None:
                temp.right = new_node
                return
            else:
                q.append(temp.right)

    # 2. Search node
    def search(self, data):
        if self.root is None:
            return False

        q = deque([self.root])

        while q:
            temp = q.popleft()

            if temp.data == data:
                return True

            if temp.left:
                q.append(temp.left)

            if temp.right:
                q.append(temp.right)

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

        q = deque([self.root])

        while q:
            temp = q.popleft()
            print(temp.data, end=" ")

            if temp.left:
                q.append(temp.left)

            if temp.right:
                q.append(temp.right)

    # 7. Height of tree
    def height(self, node):
        if node is None:
            return 0

        return 1 + max(
            self.height(node.left),
            self.height(node.right)
        )

    # 8. Count total nodes
    def count_nodes(self, node):
        if node is None:
            return 0

        return (1 + self.count_nodes(node.left)
                  + self.count_nodes(node.right))

    # 9. Count leaf nodes
    def count_leaf_nodes(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return (self.count_leaf_nodes(node.left)
                + self.count_leaf_nodes(node.right))

    # 10. Count internal nodes
    def count_internal_nodes(self, node):
        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 0

        return (1 + self.count_internal_nodes(node.left)
                  + self.count_internal_nodes(node.right))

    # 11. Find minimum value
    def minimum(self, node):
        if node is None:
            return None

        values = [node.data]

        left = self.minimum(node.left)
        right = self.minimum(node.right)

        if left is not None:
            values.append(left)

        if right is not None:
            values.append(right)

        return min(values)

    # 12. Find maximum value
    def maximum(self, node):
        if node is None:
            return None

        values = [node.data]

        left = self.maximum(node.left)
        right = self.maximum(node.right)

        if left is not None:
            values.append(left)

        if right is not None:
            values.append(right)

        return max(values)

    # 13. Delete node (deepest rightmost replacement)
    def delete(self, data):
        if self.root is None:
            return

        q = deque([(self.root, None)])
        target = None
        deepest = None
        deepest_parent = None

        while q:
            current, parent = q.popleft()
            deepest = current
            deepest_parent = parent

            if current.data == data and target is None:
                target = current

            if current.left:
                q.append((current.left, current))

            if current.right:
                q.append((current.right, current))

        if target is None:
            return

        if deepest_parent is None:
            self.root = None
            return

        target.data = deepest.data

        if deepest_parent.right is deepest:
            deepest_parent.right = None
        else:
            deepest_parent.left = None

    # 14. Mirror tree
    def mirror(self, node):
        if node:
            node.left, node.right = node.right, node.left
            self.mirror(node.left)
            self.mirror(node.right)

    # 15. Check identical trees
    def identical(self, a, b):
        if a is None and b is None:
            return True

        if a is None or b is None:
            return False

        return (
            a.data == b.data
            and self.identical(a.left, b.left)
            and self.identical(a.right, b.right)
        )


# -------------------------------
# MAIN PROGRAM
# -------------------------------

bt = BinaryTree()

# Insert elements
for value in [10, 20, 30, 40, 50, 60, 70]:
    bt.insert(value)

print("Inorder:")
bt.inorder(bt.root)

print("\nPreorder:")
bt.preorder(bt.root)

print("\nPostorder:")
bt.postorder(bt.root)

print("\nLevel Order:")
bt.level_order()

print("\n\nSearch 40:", bt.search(40))

print("Height:", bt.height(bt.root))

print("Total Nodes:", bt.count_nodes(bt.root))

print("Leaf Nodes:", bt.count_leaf_nodes(bt.root))

print("Internal Nodes:", bt.count_internal_nodes(bt.root))

print("Minimum:", bt.minimum(bt.root))

print("Maximum:", bt.maximum(bt.root))

# Delete node
bt.delete(30)
print("\nAfter deleting 30:")
bt.level_order()

# Mirror tree
bt.mirror(bt.root)
print("\n\nAfter mirroring:")
bt.level_order()

