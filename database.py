"""
data+table= database

SQLite-->lightweighted database built into python
it doesn't need any installation

core idea--
SQL->interact with database
sql is a structured query language

"""

import sqlite3

def init_db():
    #connect to the database(it creates 'books.db' if it doesn't exist)
    conn = sqlite3.connect('books.db')
    cursor= conn.cursor()
    
    #create a 'Table' (like a structured excel sheet)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            price REAL,
            availability TEXT)
            ''')
    conn.commit()
    conn.close()
    
def save_books_to_db(books):
    conn= sqlite3.connect('books.db')
    cursor= conn.cursor()
    
    #insert the data
    for book in books:
        cursor.execute('''
            INSERT INTO books(title,price,availability)
            VALUES(?,?,?)
            ''', (book['title'], book['price'],book['availability']))
    conn.commit()
    conn.close()
    print(f"Successfully saved {len(books)} books to the database!")
      
  