lst = []
c = 0
while l1:
    sum = l1.val + l2.val + c
    l2.val = sum % 10
    c = sum // 10
return l2