class ListNode:
    def __init__(self, val=0, next: ListNode | None = None):
        self.val = val
        self.next = next

def list_to_linkedlist(lst):
    dummy = ListNode()
    curr = dummy
    for num in lst:
        curr.next = ListNode(num)
        curr = curr.next
    return dummy.next

def linkedlist_to_list(node):
    result = []
    while node:
        result.append(node.val)
        node = node.next
    return result

class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return None
        
        fast = head.next.next
        slow = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        slow.next = slow.next.next
        
        return head

if __name__ == "__main__":
    ans = Solution()
    head = list_to_linkedlist([1,3,4,7,1,2,6])
    result = ans.deleteMiddle(head)
    result = linkedlist_to_list(result)
    print(result)