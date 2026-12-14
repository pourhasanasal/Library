import questionary 
from library.library import Library


#اعتبار سنجی برای سال تا برنامه با ورودی حروفی کرش نکنه
def check_number(text):
    if text.strip().isdigit():
        return True
    return "Enter a number"
#این فقط چک میکنه ورودی عدده یا نه

def check_not_empthy(text):
    if text.strip():
          return True
    return "can't be empty"
#این تابع جلوی ثبت نام خالی مثل " رو میگیره"

def ask_int(message):
    answer = questionary.text(message , validate= check_number).ask()
    if answer is None :
        return None
        print("Plz enter a number")
    return int(answer)
#ولی این هم از بالایی کمک میگیره هم جواب رو به عدد تبدیل میکنه و اگه کاربر منصرف شد نان برمیگردونه

def main ():
    lib = Library()

    while True:
        choice = questionary.select( "what do you want to do ?" , choices=["show all books" , "add book" , "search books" , "add member" , "show all members" , "show member details" , "lend book" , "return book" , "remove book" ,  "Exit"] ,).ask()

        if choice == "show all books":
            for book in lib.get_all_books():
                print(book)

        elif choice == "add book" :
            title = questionary.text("Title :" , validate=check_not_empthy).ask()
            author = questionary.text("Author :" ,  validate=check_not_empthy).ask()
            year = questionary.text("Year :" , validate=check_number).ask()
            #از تابعی که بالا نوشتیم کمک میگیریم
            if None in (title , author , year):
                continue
            print(lib.add_book(title , author , int(year)))

        elif choice == "search books":
            query = questionary.text("search for :").ask()
            if query is None :
                continue
            results = lib.search_books(query)
            if not results:
                print("Couldn't find")
            for book in results:
                print(book)

        elif choice == "add member":
            name = questionary.text("Name :", validate=check_not_empthy).ask()
            if name is None :
                continue
            print(lib.add_member(name))

        elif choice == "show all members":
            for member in lib.get_all_members():
                print(member)
#چون در ریدمی گفته مشاهده جزییات یک عضو و جست و جو و نمایش اطلاعات عضو
        elif choice == "show member details":
            member_id = ask_int("Enter member id :")
            if member_id is None :
                continue
            member = lib.get_member(member_id)
            if member is None:
                print("member nist")
            else:
                print(member)
                

        elif choice == "lend book":
            book_id = ask_int("Book id :")
            member_id = ask_int("Member id : ")
            if None in (book_id , member_id):
                continue
            print(lib.lend_book(book_id , member_id))

        elif choice == "return book":
                book_id = ask_int("Book id :")
                if book_id is not None :
                    print(lib.return_book(book_id))

        elif choice == "remove book":
                    book_id = ask_int("Book id :")
                    if book_id is not None :
                        print(lib.remove_book(book_id))

        else:
            break

if __name__=="__main__":
    main()