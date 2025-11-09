import sys
sys.setrecursionlimit(10000)
input = sys.stdin.readline


class Node:
    __slots__ = ("val", "l", "r")

    def __init__(self, val):
        self.l = None
        self.r = None
        self.val = val


def recursion_insert(root, value):
    if root is None:
        return Node(value)

    if root.val > value:
        root.l = recursion_insert(root.l, value)
    else:
        root.r = recursion_insert(root.r, value)

    return root


def iterative_insert(root, value):
    if root is None:
        return Node(value)

    curr = root

    while True:
        if curr.val > value:
            if curr.l is None:
                curr.l = Node(value)
                break
            curr = curr.l

        else:
            if curr.r is None:
                curr.r = Node(value)
                break
            curr = curr.r

    return root


def find(root, target) -> bool:
    if root is None:
        return -1

    if root.val == target:
        return root

    if root.val > target:
        return find(root.l, target)

    return find(root.r, target)


def get_succesor(root):
    curr = root.r
    while curr and curr.l:
        curr = curr.l
    return curr


def delete(root, x):
    if root is None:
        return -1

    if root.val > x:
        root.l = delete(root.l. x)
    elif root.val < x:
        root.r = delete(root.r, x)
    else:
        if root.r is None and root.l is None:
            return None

        if root.r is None:
            return root.l
        if root.l is None:
            return root.r

        s = get_succesor(root)
        root.val = s
        root.r = delete(root.r, s.val)

    return root


def InOrder(root, arr):
    if root:
        InOrder(root.l)
        arr.append(root.val)
        InOrder(root.r)


def PreOrder(root, arr):
    if root:
        arr.append(root.val)
        PreOrder(root.l)
        PreOrder(root.r)


def iterative_preorder(root):
    if not root:
        return []
    stack = [root]
    v = []
    while stack:
        node = stack.pop()
        v.append(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return v
