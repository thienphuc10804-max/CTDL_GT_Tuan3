class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def bubble_sort_linked(head):
    if not head:
        return head
    swapped = True
    while swapped:
        swapped = False
        curr = head
        while curr.next:
            if curr.val > curr.next.val:
                curr.val, curr.next.val = curr.next.val, curr.val
                swapped = True
            curr = curr.next
    return head

# Hàm tiện ích in danh sách
def print_list(head):
    curr = head
    while curr:
        print(curr.val, end="→")
        curr = curr.next
    print("null")

# Ví dụ
head = Node(1)
head.next = Node(3)
head.next.next = Node(2)

print("Ban đầu:")
print_list(head)
head = bubble_sort_linked(head)
print("Sau sắp xếp:")
print_list(head)
