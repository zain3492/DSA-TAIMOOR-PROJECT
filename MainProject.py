# ============================================================
# PROJECT 1: Linked List — Phone Book
# Data Structure: SINGLY LINKED LIST
# Real-World Application: Mobile Phone Contact Management
# ============================================================

class Contact:
    """One contact = one node in the linked list."""
    def __init__(self, name, phone):
        self.name  = name    # contact name
        self.phone = phone   # phone number
        self.next  = None    # pointer to next contact node

class PhoneBook:
    """
    Phone Book using Singly Linked List.
    Each contact is a node. Nodes connected by 'next' pointer.
    """
    def __init__(self):
        self.head = None   # start of the list (first contact)

    # ── ADD contact at end ──────────────────────────────────
    def add_contact(self, name, phone):
        """Add new contact at the END of the phone book."""
        new_contact = Contact(name, phone)   # create new node

        if self.head is None:                # if list is empty
            self.head = new_contact          # new node becomes head
        else:
            current = self.head              # start from head
            while current.next:              # go to last node
                current = current.next
            current.next = new_contact       # attach new node at end

        print(f"  [+] Contact Added  : {name}  |  {phone}")

    # ── SEARCH contact by name ──────────────────────────────
    def search_contact(self, name):
        """Search contact by name — traverse from head."""
        current = self.head       # start from head
        position = 1              # track position number

        while current:            # loop until end of list
            if current.name.lower() == name.lower():   # case insensitive match
                print(f"  [Found] Position {position}: {current.name}  |  {current.phone}")
                return current
            current  = current.next    # move to next node
            position += 1

        print(f"  [!] '{name}' not found in phone book.")
        return None

    # ── DELETE contact by name ──────────────────────────────
    def delete_contact(self, name):
        """Delete contact by name from the linked list."""
        if self.head is None:          # empty list
            print("  [!] Phone book is empty.")
            return

        # If head node is the one to delete
        if self.head.name.lower() == name.lower():
            self.head = self.head.next       # move head to next node
            print(f"  [-] Deleted: {name}")
            return

        # Traverse to find the node just BEFORE the target
        current = self.head
        while current.next:
            if current.next.name.lower() == name.lower():
                current.next = current.next.next    # skip the target node
                print(f"  [-] Deleted: {name}")
                return
            current = current.next

        print(f"  [!] '{name}' not found.")

    # ── DISPLAY all contacts ────────────────────────────────
    def display_all(self):
        """Show all contacts in the phone book."""
        if self.head is None:
            print("  Phone book is empty.")
            return

        print("\n  ┌─────────────────────────────────────┐")
        print("  │         PHONE BOOK CONTACTS         │")
        print("  ├────┬──────────────────┬─────────────┤")
        print("  │ No │ Name             │ Phone       │")
        print("  ├────┼──────────────────┼─────────────┤")

        current = self.head
        count   = 1
        while current:
            print(f"  │ {count:<2} │ {current.name:<16} │ {current.phone:<11} │")
            current = current.next
            count  += 1

        print("  └────┴──────────────────┴─────────────┘")
        print(f"  Total Contacts: {count - 1}")

    # ── COUNT contacts ──────────────────────────────────────
    def count(self):
        """Count total number of contacts."""
        total   = 0
        current = self.head
        while current:
            total  += 1
            current = current.next
        return total


# ============================================================
#  LIVE DEMO
# ============================================================

def run_demo():
    print("=" * 50)
    print("    PHONE BOOK using SINGLY LINKED LIST")
    print("    Data Structure Project — Python")
    print("=" * 50)

    pb = PhoneBook()

    print("\n--- Adding Contacts ---")
    pb.add_contact("Ali Khan",    "0300-1234567")
    pb.add_contact("Sara Ahmed",  "0321-9876543")
    pb.add_contact("Bilal Raza",  "0333-1112222")
    pb.add_contact("Ayesha Noor", "0345-5556666")
    pb.add_contact("Usman Tariq", "0311-7778888")

    pb.display_all()

    print("\n--- Searching Contacts ---")
    pb.search_contact("Sara Ahmed")
    pb.search_contact("Zara")        # not found

    print("\n--- Deleting a Contact ---")
    pb.delete_contact("Bilal Raza")
    pb.display_all()

    print("\n--- Adding One More ---")
    pb.add_contact("Fatima Malik", "0322-3334444")
    pb.display_all()

    print("\n" + "=" * 50)
    print("  WHY LINKED LIST?")
    print("  - Easy to INSERT/DELETE without shifting elements")
    print("  - Dynamic size — grows as contacts increase")
    print("  - No wasted memory (unlike fixed arrays)")
    print("=" * 50)

if __name__ == "__main__":
    run_demo()
