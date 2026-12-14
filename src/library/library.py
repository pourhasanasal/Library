from difflib import SequenceMatcher

from library.models import Book , Member

def get_score(pair):
    return pair[0]

class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.next_book_id = 1
        self.next_member_id = 1

    def add_book(self, title , author , publication_year):
        book = Book(self.next_book_id , title , author , publication_year)
        self.books[book.id] = book
        self.next_book_id += 1
        return f'Book added with id {book.id}'

    def remove_book (self , book_id):
        book = self.books.get(book_id)
        if book is None:
            return "Book is not found"
        if book.borrowed_by is not None:
            return "Thatbook is barrowed so u can't remove it sir :> "
        del self.books[book_id]
        return "book removed"

    def get_all_books(self):
        return list(self.books.values())

    def add_member(self , name):
        member = Member(self.next_member_id , name)
        self.members[member.id] = member
        self.next_member_id += 1
        return f"Member added successfuly with id : {member.id}"

    def get_all_members(self):
        return list(self.members.values())

    def get_member (self , member_id):
        return self.members.get(member_id)

    #امانت دادن 
    def lend_book(self , book_id , member_id):
        book = self.books.get(book_id)
        member = self.members.get(member_id)
        if None in (book , member) :
            return"Book/Member is not found"
        if book.borrowed_by is not None:
            return "Book has been barrowed :> "
        book.borrowed_by = member.id 
        member.borrowed_books.append(book.id)
        return f" The {book.title} lent to {member.name} "

    def return_book(self , book_id):
        book = self.books.get(book_id)
        if book is None:
            return "Book not found "
        if book.borrowed_by is None:
            return "Book is not borrowed"
        member = self.members[book.borrowed_by]
        member.borrowed_books.remove(book.id)
        book.borrowed_by = None
        return f" The {book.title} returned by {member.name}"

    def search_books(self , query):
        query = query.strip().lower()
        if not query:
            return[]
        results = []
        for book in self.books.values():
            best = 0
            for value in vars(book).values():
                if value is None :
                    continue
                text = str(value).lower()
                if text == query :
                    score = 1.0
                elif query in text :
                    score = 0.9
                else:
                    words = text.split()
                    score = max((SequenceMatcher(None , query, w).ratio() for w in words) , default=0)
                best = max(best , score)
            if best >= 0.6 :
                results.append((best , book))
        results.sort(key=get_score , reverse=True)
        return [book for score , book in results]
        

