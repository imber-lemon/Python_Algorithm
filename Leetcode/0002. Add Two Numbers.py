c = 0
lst = []
while l1 and l2:
    sum = l1.val + l2.val + c
    lst.append(sum % 10)
    c = sum // 10
    print(sum % 10)
    l1 = l1.next
    l2 = l2.next
print(lst)

l3 = ListNode(lst[0])
for i in range(1, len(lst)):
    l3.next = ListNode(lst[i])
return l3