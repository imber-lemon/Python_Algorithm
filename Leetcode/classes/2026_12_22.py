from LinkedLSTS import *

l = [1, 2, 3, 4, 5]
llist = l.list_to_linked()

llist.index_insert(10, 4)
lst = llist.linked_to_lst()
print(lst)

