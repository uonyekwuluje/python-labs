class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def prepend(self, data):
        """Prepend to Start of LinkedList"""
        new_node = Node(data)
        
        if self.head == None:
            print("LinkedList Empty. Adding new Node")
            self.head = new_node
            return
        else:
            new_node.next = self.head
            self.head = new_node


    def append(self, data):
        """Append to End of LinkedList"""
        current = self.head
        while current.next:
            current = current.next

        new_node = Node(data)
        current.next = new_node


    def delete(self, key):
        """Delete Key in Linkedlist"""
        current = self.head

        if current and current.data == key:
            self.head = current.next
            return

        prev = None
        while current:
            if current and current.data != key:
                prev = current
                current = current.next

        if current:
            prev.next = current.next



    def display(self):
        """Display LinkedList"""
        current = self.head
        while current:
            print(f"{current.data} ->", end=" ")
            current = current.next
        print()

    def search(self, key):
        """Search for Key"""
        current = self.head
        while current:
            if current.data == key:
                return True
            current = current.next
        return False    



if __name__ == '__main__':
    llist = LinkedList()
    llist.prepend(3)
    llist.prepend(9)
    llist.prepend(7)
    llist.prepend(4)
    llist.display()
    llist.append(12)
    llist.append(22)
    llist.display()
    print(llist.search(5))
    llist.delete(4)
    llist.display()
