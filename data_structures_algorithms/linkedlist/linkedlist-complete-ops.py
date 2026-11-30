
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None

    # 1. Insert at beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # 2. Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    # 3. Insert at a position (0-based)
    def insert_at_position(self, data, position):
        if position < 0:
            raise IndexError("Invalid position")

        if position == 0:
            self.insert_beginning(data)
            return

        current = self.head

        for _ in range(position - 1):
            if current is None:
                raise IndexError("Position out of range")
            current = current.next

        if current is None:
            raise IndexError("Position out of range")

        new_node = Node(data)
        new_node.next = current.next
        current.next = new_node

    # 4. Insert after a given value
    def insert_after(self, target, data):
        current = self.head

        while current:
            if current.data == target:
                new_node = Node(data)
                new_node.next = current.next
                current.next = new_node
                return True

            current = current.next

        return False

    # 5. Delete from beginning
    def delete_beginning(self):
        if self.head is None:
            return None

        deleted = self.head.data
        self.head = self.head.next
        return deleted

    # 6. Delete from end
    def delete_end(self):
        if self.head is None:
            return None

        if self.head.next is None:
            deleted = self.head.data
            self.head = None
            return deleted

        current = self.head

        while current.next.next:
            current = current.next

        deleted = current.next.data
        current.next = None

        return deleted

    # 7. Delete by value (first occurrence)
    def delete_value(self, value):
        if self.head is None:
            return False

        if self.head.data == value:
            self.head = self.head.next
            return True

        current = self.head

        while current.next:
            if current.next.data == value:
                current.next = current.next.next
                return True

            current = current.next

        return False

    # 8. Delete at position (0-based)
    def delete_at_position(self, position):
        if position < 0:
            raise IndexError("Invalid position")

        if self.head is None:
            raise IndexError("List is empty")

        if position == 0:
            return self.delete_beginning()

        current = self.head

        for _ in range(position - 1):
            if current.next is None:
                raise IndexError("Position out of range")
            current = current.next

        if current.next is None:
            raise IndexError("Position out of range")

        deleted = current.next.data
        current.next = current.next.next

        return deleted

    # 9. Search an element
    def search(self, value):
        current = self.head
        position = 0

        while current:
            if current.data == value:
                return position

            current = current.next
            position += 1

        return -1

    # 10. Display linked list
    def display(self):
        current = self.head
        result = []

        while current:
            result.append(str(current.data))
            current = current.next

        print(" -> ".join(result) + " -> None")

    # 11. Count nodes
    def length(self):
        count = 0
        current = self.head

        while current:
            count += 1
            current = current.next

        return count

    # 12. Reverse linked list
    def reverse(self):
        previous = None
        current = self.head

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        self.head = previous

    # 13. Find middle element
    def find_middle(self):
        if self.head is None:
            return None

        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow.data

    # 14. Find nth node from end (n starts at 1)
    def nth_from_end(self, n):
        if n <= 0:
            return None

        first = self.head
        second = self.head

        for _ in range(n):
            if first is None:
                return None
            first = first.next

        while first:
            first = first.next
            second = second.next

        return second.data

    # 15. Remove duplicates (preserves first occurrence)
    def remove_duplicates(self):
        seen = set()
        current = self.head
        previous = None

        while current:
            if current.data in seen:
                previous.next = current.next
            else:
                seen.add(current.data)
                previous = current

            current = current.next

    # 16. Sort linked list (merge sort)
    def sort(self):
        self.head = self._merge_sort(self.head)

    def _merge_sort(self, head):
        if head is None or head.next is None:
            return head

        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        slow.next = None

        left = self._merge_sort(head)
        right = self._merge_sort(second)

        return self._merge(left, right)

    def _merge(self, left, right):
        dummy = Node(0)
        tail = dummy

        while left and right:
            if left.data <= right.data:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next

            tail = tail.next

        tail.next = left if left else right

        return dummy.next

    # 17. Find maximum
    def find_max(self):
        if self.head is None:
            return None

        maximum = self.head.data
        current = self.head.next

        while current:
            maximum = max(maximum, current.data)
            current = current.next

        return maximum

    # 18. Find minimum
    def find_min(self):
        if self.head is None:
            return None

        minimum = self.head.data
        current = self.head.next

        while current:
            minimum = min(minimum, current.data)
            current = current.next

        return minimum

    # 19. Clear linked list
    def clear(self):
        self.head = None

    # 20. Convert linked list to Python list
    def to_list(self):
        result = []
        current = self.head

        while current:
            result.append(current.data)
            current = current.next

        return result



ll = LinkedList()

# Insert operations
ll.insert_beginning(20)
ll.insert_beginning(10)
ll.insert_end(30)
ll.insert_end(40)

print("Original list:")
ll.display()

# Insert at position
ll.insert_at_position(25, 2)
ll.display()

# Insert after value
ll.insert_after(30, 35)
ll.display()

# Search
print("Position of 30:", ll.search(30))

# Count
print("Length:", ll.length())

# Delete operations
ll.delete_beginning()
ll.delete_end()
ll.delete_value(25)
ll.display()

# Middle element
print("Middle:", ll.find_middle())

# Nth node from end
print("2nd from end:", ll.nth_from_end(2))

# Reverse
ll.reverse()
print("Reversed:")
ll.display()

# Find maximum and minimum
print("Maximum:", ll.find_max())
print("Minimum:", ll.find_min())

# Sort
ll.sort()
print("Sorted:")
ll.display()

# Convert to Python list
print("Python list:", ll.to_list())

# Clear
ll.clear()
print("After clearing:")
ll.display()

