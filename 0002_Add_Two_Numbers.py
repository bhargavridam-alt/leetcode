# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        a = []
        b = []
        while l1:
            a.append(str(l1.val))
            l1 = l1.next
        while l2:
            b.append(str(l2.val))
            l2 = l2.next
        x =  str(int("".join(a[::-1]))+int("".join(b[::-1])))
        a = []
        for i in x[::-1]:
            a.append(int(i))
        p = ListNode(a[0])
        h = p
        for i in range(1,len(a)):
            p.next = ListNode(a[i])
            p = p.next
        return h