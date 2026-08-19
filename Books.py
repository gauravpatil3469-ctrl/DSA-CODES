books=[]
print("Enter details of 10 libary books:")
for i in range(10):
    print("\nBook ",i+1)
    book_id =int(input("Enter book ID"))
    Title =input("Enter book title: ")
    author =input("Enter author name: ")
    price =float(input("Enter book price"))

    book={
        "id":book_id,
        "title":Title,
        "author":author,
        "price": price,

    }
    books.append(book)
    #Search for book
    search_id =int(input("Enter book ID to search"))
    comparisons =0
    found=False
    #Linear search
    for book in books:
        comparisons +=1
        if book["id"]== search_id:
            print("\n book found")
            print("Book ID :",book["id"])
            print("Title name:",book["Title"])
            print("author name:",book["author"])
            print("Book price:",book["price"])
            found=True
            break
        #Display result
        if not found:
            print("\n Book not found")
            print("Number of comparisons:",comparisons)
