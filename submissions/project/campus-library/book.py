from item import Item


class Book(Item):
    def __init__(self, title, author, copies=1):
        super().__init__(title, author)
        self._copies = copies

    @property
    def available(self):
        return self._copies

    def borrow(self):
        if self._copies >= 1:
            self._copies -= 1
            return True
        return False

    def give_back(self):
        self._copies += 1

    def describe(self):
        return f"{self.title} by {self.author} ({self.available} available)"

    def loan_days(self):
        return 14

    @classmethod
    def from_line(cls, line):
        title, author, copies = line.split(";")
        return cls(title, author, int(copies))

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r}, {self._copies})"

    def __eq__(self, other):
        if type(self) is not type(other):
            return False
        return self.title == other.title and self.author == other.author

    def __hash__(self):
        return hash((type(self), self.title, self.author))

    def __lt__(self, other):
        if not isinstance(other, Item):
            return NotImplemented
        return self.title < other.title
