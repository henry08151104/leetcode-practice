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
    def hasPathSum(self, root, targetSum: int) -> bool:
        if root is None:
            return False
        elif root.right is None and root.left is None:
            return targetSum - root.val == 0
        else:
            targetSum -= root.val
            return self.hasPathSum(root.right, targetSum) or self.hasPathSum(root.left, targetSum)


if __name__ == "__main__":
    root = build_tree([1, 2, 3])
    solution = Solution()
    print(solution.hasPathSum(root, 5))
