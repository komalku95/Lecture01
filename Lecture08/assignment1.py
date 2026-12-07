class Publication:
    def __init__(self, name):
        self.name = name

class Book(Publication):
    def __init__(self, name, author, page_count):
        super().__init__(name)
        self.author = author
        self.page_count = page_count

    def print_information(self):
        print(f'Book: {self.name}, Author: {self.author}, pages: {self.page_count}')

class Magazine(Publication):
    def __init__(self, name, chief_editor):
        super().__init__(name)
        self.chief_editor = chief_editor

    def print_information(self):
        print(f'Magazine: {self.name}, Chief Editor: {self.chief_editor}')

pub1 = Magazine('Donald Duck', 'Aki Hyyppa')
pub2 = Book('Compartment No. 6', 'Rosa Liksom', 192)

pub1.print_information()
pub2.print_information()