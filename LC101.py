class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


class Solution:
    def isSymmetric(self, root):
        if not root:
            return True
        else:
            return self.isMirror(root.left, root.right)

    def isMirror(self, left, right):
        if left is None and right is None:
            return True
        elif (left is None and right) or (left and right is None):
            return False
        else:
            if left.val == right.val:
                return self.isMirror(left.left, right.right) and self.isMirror(left.right, right.left)
            else:
                return False


if __name__ == "__main__":
    root = build_tree([1, 2, 2, None, 3, None, 3])
    solution = Solution()
    print(solution.isSymmetric(root))
