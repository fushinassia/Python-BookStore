import json,os
choice=0
run=True
books=[]

def load_books(filename):
    global books
    with open(filename,"r", encoding="utf-8")as file:
        books=json.load(file)

def create_books():
   if(not os.path.exists("books.json")):
    
      myBooks=[{"id":1,"Title":"1984", "Author":"George Orwell","Price":12.5,"Available":True},
      {"id":2,"Title":"To Kill a MockingBird", "Author":"Harper Lee","Price":14.0,"Available":False},
      {"id":3,"Title":"The Hobbit", "Author":"J.R.R. Tolkien","Price":15.5,"Available":True}]

      with open("books.json", "a", encoding="utf-8")as file:
            json.dump(myBooks, file, ensure_ascii=False)


def UI():
 print("My Bookstore v0.1\nSelect an action(1-6)\n 1)Display All Books.\n 2)Add a New Book.\n 3)Update the Price for a Book.\n 4)Save Books to File.\n 5)Exit Program.")

def display_books():
   global books
   os.system("cls")
   print("Available Books:")
   for book in books:
      if book["Available"]:
         print(f"-{book['Title']} {book['Author']}:{book['Price']}€")
   os.system("pause")

def add_books():
   global books
   title=input("Enter the Title of the Book:")
   author=input("Enter the Author of the Book:")
   price=input("Enter the Price of the Book:")
   available=input("Enter the Availability of the Book:")
   new_book={"id":len(books)+1,"Title":title, "Author":author, "Price":price, "Available":available}
   books.append(new_book)
   print("\nBook was Added!")
   os.system("pause")

def update_price():
   global books
   title=input("Enter the Title of the Book:")
   price=input("Enter the NEW Price of the Book:")
   for book in books:
      if book["Title"]==title:
         book["Price"]=price
   os.system("pause")   

def save_books():
   global books
   with open("books.json", "w", encoding="utf-8")as file:
      json.dump(books, file, indent=2, ensure_ascii=False)
   os.system("pause") 

create_books()
load_books("books.json")
while(run==True):
   os.system("cls")
   UI()
   choice=int(input("Enter your Choice: "))
   match(choice):
      case 1: display_books()
      case 2: add_books()
      case 3: update_price()
      case 4: save_books()
      case 5: run=False
      case _: print("Please enter only numbers between 1 and 5"); os.system("pause")
print("Have a nice day!")
