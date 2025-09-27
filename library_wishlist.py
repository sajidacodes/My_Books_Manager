library_books = []
Wish_books = []
existing_book = input("Enter the name of a book you own:\n")
if existing_book:
  library_books.append(existing_book)
  existing_book2 = input("Enter the name of another book you own (or press 'Enter' to skip)\n")
  if existing_book2:
     library_books.append(existing_book2)
     print("\n----Your library----")
     print(library_books)
  else:
   print("\n----Your library----")
   print(library_books)
  wish = input("Enter the name of a book you wish to have in the future:\n")
  if wish:
     Wish_books.append(wish)
     wish2 = input("Enter the name of another book you wish to have (or press 'Enter' to skip):\n")
     if wish2:
      Wish_books.append(wish2)
      print("\n----Your Wishlist----")
      print(Wish_books)
     else:
      print("\n----Your Wishlist----")
      print(Wish_books)
     book_Ob = input("Enter the name of a book from the wish list that you have obtained (or press 'Enter' to skip:)\n")
     if book_Ob:
      library_books.append(book_Ob)
      if book_Ob in Wish_books:
        Wish_books.remove(book_Ob)
        print("\n----Updated library----")
        print(library_books)
        print("\n----Updated Wishlist----")
        print(Wish_books)
      else:
       print("\n----Updated library----")
       print(library_books)
     else:
      print("\n----library not updated---- ")
      print(library_books)
      print("\n----Wishlist not updated----")
      print(Wish_books)
       
     book_donate = input("Enter the name of a book from your library you wish to donate (or press 'Enter' to skip):\n")
     if book_donate:
      if book_donate in library_books:
       library_books.remove(book_donate)
       print("\n----Final library after Donations----")
       print(library_books)
      else:
        print("\n----Final library after Donations----")
        print(library_books)

     else:
      print("\n----The Final library Without Donations----")
      print(library_books)

  else:
     print("Do not leave the question blank!, you must enter the name of the book.")
else:
  print("Do not leave the question blank!, you must enter the name of the book.")

   





   