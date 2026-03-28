import requests
import csv
from parser import parse_books
from crawler import start_crawling
from database import init_db, save_books_to_db

url="https://books.toscrape.com/"
headers= {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers= headers)
books = parse_books(response.text)

for book in books:
    print(book) 
    


#creates a file. 'w' means write
with open('my_books.csv', mode='w', newline='', encoding='utf-8') as file:
    writer= csv.writer(file)
    
    #header
    writer.writerow(["Title", "Price","Availability"])
    #write the data
    for book in books:
        #'book' is currntly a dictionary like {'title':'...', 'price':...}
        #we need to write just the values to the row
        writer.writerow([book['title'], book['price'], book['availability']])
print("Done! Check your folder for my_books.csv")

def main():
    #initialising the database(create the table)
    print("Initializing database...")
    init_db()
    
    #starting the crawler:
    url="https://books.toscrape.com/"
    print(f"Starting to scrape {url}...")
    all_books = start_crawling(url)
    #save to database
    if all_books:
        print(f"Found {len(all_books)} books. Saving to database...")
        save_books_to_db(all_books)
        print("All done! you can now checek books.db")
    else:
        print("No books found. Check your parser logic!")
        
if __name__== "__main__":
    main()
    
    
    
"""
import sqlite3: This is like importing a "Database Manager." SQLite is a tiny, powerful database that lives in a single file on your computer (no internet or server needed).

sqlite3.connect('books.db'): This is the "Open File" command. If books.db doesn't exist, Python creates it. It’s like creating a new Excel workbook.

conn.cursor(): Think of the Connection (conn) as the physical cable to the database. The Cursor is the person holding the pen. You use the cursor to "write" commands to the database.

CREATE TABLE IF NOT EXISTS: This is the "Blueprint." We tell the database: "If you don't already have a table named 'books', make one with these columns: ID (a unique number), Title 
(text), Price (a decimal number), and Availability (text)."

INSERT INTO books ... VALUES (?, ?, ?):

The ? marks: These are "Reserved Seats." We don't put the actual data in the command string because of security. Instead, we say "Put a value here later."

This prevents SQL Injection, which is how hackers trick databases into deleting data.

conn.commit(): This is the "Save" button. If you don't call commit(), your changes are temporary and will vanish when the program ends.

conn.close(): This is "Hanging up the phone." It tells the computer you’re done with the file so other programs can use it.
"""

    
 

