# avl tree - a binary search tree that stays balanced
# after every insert and delete the height of the two sides
# of any node differs by at most 1, so search stays fast

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def height(node):
    if node is None:
        return 0
    return node.height


def balance(node):
    if node is None:
        return 0
    return height(node.left) - height(node.right)


def update_height(node):
    node.height = 1 + max(height(node.left), height(node.right))


def rotate_right(y):
    x = y.left
    rest = x.right
    x.right = y
    y.left = rest
    update_height(y)
    update_height(x)
    return x


def rotate_left(x):
    y = x.right
    rest = y.left
    y.left = x
    x.right = rest
    update_height(x)
    update_height(y)
    return y


def fix(node):
    # rebalance a node after its children changed
    update_height(node)
    b = balance(node)

    if b > 1 and balance(node.left) >= 0:
        return rotate_right(node)
    if b < -1 and balance(node.right) <= 0:
        return rotate_left(node)
    if b > 1 and balance(node.left) < 0:
        node.left = rotate_left(node.left)
        return rotate_right(node)
    if b < -1 and balance(node.right) > 0:
        node.right = rotate_right(node.right)
        return rotate_left(node)
    return node


def insert(node, key):
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        return node  # duplicate, ignore
    return fix(node)


def smallest(node):
    while node.left is not None:
        node = node.left
    return node


def delete(node, key):
    if node is None:
        return None
    if key < node.key:
        node.left = delete(node.left, key)
    elif key > node.key:
        node.right = delete(node.right, key)
    else:
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left
        # two children: replace with the next smallest value
        nxt = smallest(node.right)
        node.key = nxt.key
        node.right = delete(node.right, nxt.key)
    return fix(node)


def search(node, key):
    if node is None or node.key == key:
        return node
    if key < node.key:
        return search(node.left, key)
    return search(node.right, key)


def inorder(node, out):
    if node is None:
        return
    inorder(node.left, out)
    out.append(node.key)
    inorder(node.right, out)


def is_balanced(node):
    # every node must have balance factor -1, 0 or 1
    if node is None:
        return True
    return abs(balance(node)) <= 1 and is_balanced(node.left) and is_balanced(node.right)


root = None
for num in [10, 20, 30, 40, 50, 25]:
    root = insert(root, num)

values = []
inorder(root, values)
print(values)  # [10, 20, 25, 30, 40, 50]
print("height:", height(root))  # 3, a plain bst would be 6 here
print("balanced:", is_balanced(root))  # True

print("found 25:", search(root, 25) is not None)  # True
print("found 99:", search(root, 99) is not None)  # False

root = delete(root, 30)
values = []
inorder(root, values)
print(values)  # [10, 20, 25, 40, 50]
print("balanced after delete:", is_balanced(root))  # True
