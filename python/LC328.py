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
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return None
        elif head.next is None or head.next.next is None:
            return head
        else:
            odd = head
            even = head.next
            even_head = head.next
            while even is not None and even.next is not None:
                odd.next = even.next
                odd = odd.next
                even.next = odd.next
                even = even.next
            odd.next = even_head
        return head
    
if __name__ == "__main__":
    ans = Solution()
    head = list_to_linkedlist([2,1,3,5,6,4,7])
    result = ans.oddEvenList(head)
    result = linkedlist_to_list(result)
    print(result)