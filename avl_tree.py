class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:

    def __init__(self):
        self.root = None
        self.log = ""
        self.rotation_message = "No rotation"

    def get_height(self, node):
        return node.height if node else 0

    def get_balance(self, node):
        if node:
            return self.get_height(node.left) - self.get_height(node.right)
        return 0

    def right_rotate(self, y):
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))

        return x

    def left_rotate(self, x):
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y

    def insert(self, node, key):

        if not node:
            return Node(key)

        if key < node.key:
            node.left = self.insert(node.left, key)
        else:
            node.right = self.insert(node.right, key)

        node.height = 1 + max(self.get_height(node.left),
                              self.get_height(node.right))

        balance = self.get_balance(node)

        # LL Rotation
        if balance > 1 and key < node.left.key:
            self.rotation_message = "LL (Right Rotation)"
            return self.right_rotate(node)

        # RR Rotation
        if balance < -1 and key > node.right.key:
            self.rotation_message = "RR (Left Rotation)"
            return self.left_rotate(node)

        # LR Rotation
        if balance > 1 and key > node.left.key:
            self.rotation_message = "LR (Left-Right Rotation)"
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # RL Rotation
        if balance < -1 and key < node.right.key:
            self.rotation_message = "RL (Right-Left Rotation)"
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    def print_tree(self, node, level=0, prefix="Root: "):
        if node:
            print(" " * (level * 4) + prefix + str(node.key))
            self.log += " " * (level * 4) + prefix + str(node.key) + "\n"

            self.print_tree(node.left, level + 1, "L--- ")
            self.print_tree(node.right, level + 1, "R--- ")


def main():

    keys = [44, 17, 32, 78, 50, 88, 48, 62, 54]

    avl = AVLTree()

    for key in keys:

        print("\nInserting:", key)
        avl.log += f"\nInserting: {key}\n"

        avl.rotation_message = "No rotation"

        avl.root = avl.insert(avl.root, key)

        print("Rotation:", avl.rotation_message)
        avl.log += f"Rotation: {avl.rotation_message}\n"

        print("Current AVL Tree:")
        avl.log += "Current AVL Tree:\n"

        avl.print_tree(avl.root)

    with open("avl_insertion_results.txt", "w", encoding="utf-8") as f:
        f.write(avl.log)

    print("\nFull log saved to avl_insertion_results.txt")


main()