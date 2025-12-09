class Book:
    def __init__(self, title, author, pages, current_page=1):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = current_page
    
    def info(self):
        print(f"'{self.title}' by {self.author}.")
    
    def read(self, pages_read):
        self.current_page = pages_read
        if self.current_page > self.pages:
            self.current_page = self.pages
        print(f"You are now on page {self.current_page} of '{self.title}'.")
    
    def progress(self):
        progress_percentage = (self.current_page / self.pages) * 100
        print(f"You have read {progress_percentage:.2f}% of '{self.title}'.")


my_book = Book("Python Crash Course", "Eric Matthes", 560)
my_book.info()
my_book.read(50)
my_book.progress()