import sqlite3

def get_cheap_books(max_price):
    #connect to the same 'brain' file
    conn= sqlite3.connect('books.db')
    cursor= conn.cursor()
    
    #the sql command:"select everything from the books table where price is less than X"
    query= "SELECT title, price FROM books WHERE price < ? ORDER BY price ASC"
    
    #execute and fetch the results:
    cursor.execute(query, (max_price,))
    results= cursor.fetchall()
    
    #print them nicely
    print(f"\n---Books cheaper than ${max_price}---")
    for row in results:
        print(f"${row[1]}-{row[0]}")
    conn.close()
    
if __name__=="__main__":
    get_cheap_books(20.0) #look for books under 20 dollars
    