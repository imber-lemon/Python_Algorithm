lenght = 0
cur = head
while cur:
    lenght += 1
    cur = cur.next
    cur = head
for i in range(lenght-n-1):
    cur = cur.next
    cur.next = cur.next.next
