class Node:
    def __init__(self, value = None):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def __str__(self):
        current_node = self.head
        s = ''
        while current_node:
            s += str(current_node.value) + '  '
            current_node = current_node.next
        return s

    def list_to_linked(self, lst):
        for i in range(len(lst) - 1, -1, -1):
            new_node = Node(lst[i])
            if self.head is None:
                self.head = new_node
            else:
                new_node.next = self.head
                self.head = new_node

    def begin_insert(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head = new_node

    def end_insert(self, data):
        node = self.head
        while node.next is not None:
            node = node.next
        node.next = Node(data)

    def avg(self):
        cur = self.head
        sum_link = 0
        c = 0
        while cur:
            sum_link += cur.value
            cur = cur.next
            c += 1
        return sum_link / c

    def linked_to_lst(self):
        lst = []
        cur = self.head
        while cur:
            lst.append(cur.value)
            cur = cur.next
        return lst

    def linked_len(self):
        cur = self.head
        l = 1
        while cur:
            l += 1
            cur = cur.next
        return l

    def delete_linked(self):
        self.head = None

    def reverse(self, llist):
        lst = llist.linked_to_lst()
        lst = lst[::-1]
        llist = lst.list_to_linked()

    def delete_node(self, ind):
        cur = self.head
        for i in range(ind-1):
            cur.next = cur.next.next

    def index_insert(self, data, ind):
        cur = self.head
        new_node = Node(data)
        for i in range(1, ind-1):
            cur = cur.next
        cur.next = new_node, new_node.next = cur.next.next

