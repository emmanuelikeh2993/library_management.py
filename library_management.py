"""Library Management System – demonstrates classes, inheritance, and composition."""

class MediaItem:
    """Base class for all library items."""
    def __init__(self, title, item_id, is_checked_out=False):
        self.title = title
        self.item_id = item_id
        self.is_checked_out = is_checked_out

    def check_out(self):
        """Mark item as checked out."""
        self.is_checked_out = True

    def return_item(self):
        """Mark item as available."""
        self.is_checked_out = False

    def get_info(self):
        """Return a formatted string with item details."""
        status = "Checked out" if self.is_checked_out else "Available"
        return f"'{self.title}' (ID: {self.item_id}) – {status}"


class Book(MediaItem):
    """Book subclass – adds author and page count."""
    def __init__(self, title, item_id, author, pages, is_checked_out=False):
        super().__init__(title, item_id, is_checked_out)
        self.author = author
        self.pages = pages

    def get_info(self):
        """Override to include author."""
        status = "Checked out" if self.is_checked_out else "Available"
        return f"'{self.title}' by {self.author} (ID: {self.item_id}) – {status}"


class DVD(MediaItem):
    """DVD subclass – adds director and duration."""
    def __init__(self, title, item_id, director, duration, is_checked_out=False):
        super().__init__(title, item_id, is_checked_out)
        self.director = director
        self.duration = duration

    def get_info(self):
        """Override to include director."""
        status = "Checked out" if self.is_checked_out else "Available"
        return f"'{self.title}' directed by {self.director} (ID: {self.item_id}) – {status}"


class Patron:
    """Represents a library patron who can borrow items."""
    def __init__(self, name, patron_id):
        self.name = name
        self.patron_id = patron_id
        self.checked_out_items = []   # list of MediaItem objects

    def borrow(self, item):
        """Borrow an item if it's available."""
        if item.is_checked_out:
            print(f"Sorry, '{item.title}' is already checked out.")
        else:
            item.check_out()
            self.checked_out_items.append(item)
            print(f"{self.name} borrowed '{item.title}'.")

    def return_item(self, item):
        """Return a borrowed item."""
        if item in self.checked_out_items:
            item.return_item()
            self.checked_out_items.remove(item)
            print(f"{self.name} returned '{item.title}'.")
        else:
            print(f"{self.name} does not have '{item.title}'.")

    def list_borrowed(self):
        """Print all items currently borrowed."""
        if not self.checked_out_items:
            print(f"{self.name} has no items checked out.")
        else:
            print(f"{self.name}'s borrowed items:")
            for item in self.checked_out_items:
                print(f"  - {item.get_info()}")


class Library:
    """Composition: a Library has many items and patrons."""
    def __init__(self, name):
        self.name = name
        self.items = []
        self.patrons = []

    def add_item(self, item):
        self.items.append(item)

    def add_patron(self, patron):
        self.patrons.append(patron)

    def find_item_by_id(self, item_id):
        for item in self.items:
            if item.item_id == item_id:
                return item
        return None

    def find_patron_by_id(self, patron_id):
        for patron in self.patrons:
            if patron.patron_id == patron_id:
                return patron
        return None

    def borrow_item(self, patron_id, item_id):
        patron = self.find_patron_by_id(patron_id)
        item = self.find_item_by_id(item_id)
        if patron is None:
            print(f"Patron ID {patron_id} not found.")
            return
        if item is None:
            print(f"Item ID {item_id} not found.")
            return
        patron.borrow(item)

    def return_item(self, patron_id, item_id):
        patron = self.find_patron_by_id(patron_id)
        item = self.find_item_by_id(item_id)
        if patron is None or item is None:
            print("Invalid patron or item ID.")
            return
        patron.return_item(item)


# ---------- Test block ----------
if __name__ == "__main__":
    print("--- Library System Test ---\n")

    # 1. Create items
    book1 = Book("1984", 101, "George Orwell", 328)
    book2 = Book("The Hobbit", 102, "J.R.R. Tolkien", 310)
    dvd = DVD("Inception", 201, "Christopher Nolan", 148)

    # 2. Create patrons
    alice = Patron("Alice", 1)
    bob = Patron("Bob", 2)

    # 3. Create library and add everything
    library = Library("City Library")
    library.add_item(book1)
    library.add_item(book2)
    library.add_item(dvd)
    library.add_patron(alice)
    library.add_patron(bob)

    # 4. Print initial status
    print("Initial items:")
    for item in library.items:
        print(f"  {item.get_info()}")
    print()

    # 5. Alice borrows 1984
    library.borrow_item(1, 101)
    alice.list_borrowed()
    print()

    # 6. Bob tries to borrow 1984 (should fail)
    library.borrow_item(2, 101)
    print()

    # 7. Alice returns 1984
    library.return_item(1, 101)
    alice.list_borrowed()
    print()

    # 8. Show final status of 1984
    print("Final status of '1984':")
    print(f"  {book1.get_info()}")
