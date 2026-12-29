class ListNode:
    def __init__(self, val=0, next: ListNode | None = None):
        self.val = val
        self.next = next


def build_linked_list(values):
    dummy = ListNode()
    current = dummy
    for v in values:
        current.next = ListNode(v)
        current = current.next
    return dummy.next


def linked_list_to_list(node):
    result = []
    while node:
        result.append(node.val)
        node = node.next
    return result


class Solution:
    def deleteDuplicates(self, head):
        current = head

        while current:
            while current.next and current.next.val == current.val:
                current.next = current.next.next
            current = current.next

        return head


if __name__ == "__main__":
    head = build_linked_list([1, 1, 2, 3, 3])
    solution = Solution()
    result = solution.deleteDuplicates(head)
    print(linked_list_to_list(result))
