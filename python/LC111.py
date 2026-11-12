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
    def minDepth(self, root) -> int:
        if root is None:
            return 0
        elif root.left is None or root.right is None:
            if root.left is None:
                return self.minDepth(root.right) + 1
            else:
                return self.minDepth(root.left) + 1
        else:
            return min(self.minDepth(root.left), self.minDepth(root.right)) + 1


if __name__ == "__main__":
    root = build_tree([2, None, 3, None, 4, None, 5, None, 6])
    solution = Solution()
    print(solution.minDepth(root))
