class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        tmphead = head
        while head:
            count += 1
            head = head.next

        if n == count:
            return tmphead.next

        head = tmphead
        for _ in range(count - n - 1):
            head = head.next

        head.next = head.next.next
        return tmphead