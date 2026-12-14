class Book :
    def __init__(self, id , title , author , publication_year):
        #ویزگی هایی که کتاب باید داشته باشه
        self.id = id
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.borrowed_by = None
    def __str__(self):
        if self.borrowed_by is None:
            status = "available"
        else:
             status = "borrowed by meber " + str(self.borrowed_by)

        return f" [{self.id}] {self.title} by {self.author} ({self.publication_year}) - {status}"   

class Member :
    def __init__(self , id , name):
        self.id = id
        self.name = name
        self.borrowed_books = []
#هر عضو یه ایدی و اسم داره و لیست کتاب ها در ابتدا خالیه
    def __str__(self):
            return f"[{self.id}]{self.name} - books: {self.borrowed_books}" 

