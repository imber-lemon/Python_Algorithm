lenght = 0
cur = head
while cur:
    lenght += 1
    cur = cur.next
if lenght == n:
    head = head.next
    return head
else:
    cur = head
    for i in range(lenght - n - 1):
        cur = cur.next
    print(cur.val)
    if cur.next and cur.next.next:
        cur.next = cur.next.next
    else:
        cur.next = None
    return head
