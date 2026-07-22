class mylab:
    def __init__(self):
        self.users={}
        self.books={}
        self.borrower_log=[]
        
    def resister_users(self, uid, uname):
        if uid in self.users:
            print("users is already exists")
            
        else:
            self.users[uid]=uname
            print(f"users with uid :{uid}, and uname :{uname} added successfully")
            
    def display_users(self):
        if not self.users:
            print("no uses in my lab")
            
        else:
            print("uid    uname")
            for i in self.users:
                print(f"{i}, {uname[i]}")
                
                
    def add_books_info(self, bid, bname):
        if bid in self.books:
            print("the uid already present in listdata")
            
        else:
            self.books[bid] = {"bname": bname,"borrow_count": 0}
            print(f"book name: {bname} added successfully")
            
    def display_books_info(self):
        if not self.books:
            print("book not have in lab")
            
        else:
            print("bid  bname")
            for i in self.books:
                print(f"{i},{bname[i]}")
                
    def borrow_books(self, uid, bid):
        if uid not in self.users:
            print("the uid is not fount in lab")
            
        if bid not in self.books:
            print("the bid not fount in my lab")
            
        self.books[bid]['borrow_count']+=1
        self.borrower_log.append((uid,bid))
        print(f"{self.users[uid]} borrowed book '{self.books[bid]['bname']}'.")
        
    def display_borrower_log_info(self):
        if not self.borrower_log:
            print("no log in the lab")
            
        else:
            print("uid  bid")
            for i in self.borrower_log:
                print(i)
                
    def most_borrowed_book(self):
        if not self.books:
            print("No Books In My Library")
            return

        max_borrow = max(self.books.values(), key=lambda b: b['borrowcount'])['borrowcount']
        most_borrowed = [b['booknm'] for b in self.books.values() if b['borrowcount'] == max_borrow]
        print("Most Borrowed Books :: ", most_borrowed, "-", max_borrow, "times")

    def least_borrowed_book(self):
        if not self.books:
            print("No Books In My Library")
            return
            
        min_borrow = min(self.books.values(), key=lambda b: b['borrowcount'])['borrowcount']
        least_borrowed = [b['booknm'] for b in self.books.values() if b['borrowcount'] == min_borrow]
        print("Least Borrowed Books :: ", least_borrowed, "-", min_borrow, "times")            
                
    def average_borrowed_books(self):
        if not self.books:
            print("No books in the library.")
            return

        total =0
        for book in self.books.values():
            total += book["borrow_count"]

        average = total / len(self.books)

        print("Average borrowed count =", average)  


    def most_frequently_borrowed(self):
        if not self.books:
            print("No books in the library.")
            return

        max_count = max(book["borrow_count"] for book in self.books.values())

        for book in self.books.values():
            if book["borrow_count"] == max_count:
                print(f"Most frequently borrowed book is '{book['bname']}' borrowed {max_count} times.")   

    def zero_borrowed_members(self):
        if not self.users:
            print("No users in the library.")
            return

        borrowed_users = []

        for uid, bid in self.borrower_log:
            borrowed_users.append(uid)

        print("Members who have not borrowed any books:")

        found = False
        for uid, uname in self.users.items():
            if uid not in borrowed_users:
                print(uid, uname)
                found = True

        if not found:
            print("All members have borrowed books.")
    
n1=mylab()

n=int(input("enter how many users you want to add : "))
for i in range(n):
    uid=int(input("enter uid: "))
    uname=input("enter uname: ")
    n1.resister_users(uid, uname)
    
n1.display_users   

n=int(input("enter the how many books you want to add: "))
for i in range(n):
    bid=int(input("enter bid: "))
    bname=input("enter bname: ")
    n1.add_books_info(bid, bname)
    
n1.add_books_info

print("which book you want to borrow for which user: ")
n=int(input("how many books you want to borrow: "))
for i in range(n):
    uid=int(input("enter uid: "))
    bid=int(input("enter bid: "))
    n1.borrow_books(uid, bid)
    
n1.display_books_info 

print("book borrower log are as follow...")
n1.display_borrower_log_info

n1.most_borrowed_book

n1.least_borrowed_book


print("Average Borrowed Books")
n1.average_borrowed_books()

print("Most Frequently Borrowed Book")
n1.most_frequently_borrowed()

print("Zero Borrowed Members")
n1.zero_borrowed_members()