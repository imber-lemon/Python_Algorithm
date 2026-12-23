class NewMember:
    def __init__(self, name = None):
        self.name = name
        self.next = None

class Queue:
    def __init__(self):
        self.head = None

    def __str__(self):
        cur = self.head
        s = ''
        while cur:
            s += str(cur.value) + '  '
            cur = cur.next
        return s

    def remove_last(self):
        cur = self.head
        while cur.next.next:
            cur = cur.next
        cur.next = None

    def add_one(self, name):
        mem = NewMember(name)
        mem.next = self.head