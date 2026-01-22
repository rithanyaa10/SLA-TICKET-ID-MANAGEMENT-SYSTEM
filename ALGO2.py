class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
def insert(root, data):
    if root is None:
        return Node(data)
    if data < root.data:
        root.left = insert(root.left, data)
    elif data > root.data:
        root.right = insert(root.right, data)
    return root
def search(root, data):
    if root is None:
        return False
    if root.data == data:
        return True
    elif data < root.data:
        return search(root.left, data)
    else:
        return search(root.right, data)
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)
root = None
while True:
    print("\nSLA Ticket ID Management")
    print("1. Insert Ticket ID")
    print("2. Search Ticket ID")
    print("3. Display Ticket IDs (Sorted)")
    print("4. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        ticket = int(input("Enter Ticket ID: "))
        root = insert(root, ticket)
    elif choice == 2:
        ticket = int(input("Enter Ticket ID to search: "))
        if search(root, ticket):
            print("Ticket Found")
        else:
            print("Ticket Not Found")
    elif choice == 3:
        print("Ticket IDs in sorted order:")
        inorder(root)
        print()
    elif choice == 4:
        print("Program Ended")
        break
    else:
        print("Invalid choice")