from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import sqlite3

# 1. CREATE THE APP (THE ENGINE)
# Logic: This MUST come first. It creates the FastAPI object that 
# handles all web requests.
app = FastAPI()

# 2. SETUP TEMPLATES (THE FACE)
# Logic: This tells Python that our HTML files are in the 'templates' folder.
templates = Jinja2Templates(directory="templates")

# 3. DATABASE HELPER FUNCTION (THE BRAIN)
# Logic: This function connects to our 'books.db' file.
def get_data_from_db(search_title=None):
    conn = sqlite3.connect('books.db')
    # This makes the data come out as a Dictionary {key: value} 
    # instead of a plain list.
    conn.row_factory = sqlite3.Row 
    cursor = conn.cursor()
    
    if search_title:
        # Using 'LIKE' with '%' allows us to find partial matches.
        # The '?' is a safety measure to prevent hackers from 
        # breaking the database.
        query = "SELECT * FROM books WHERE title LIKE ?"
        cursor.execute(query, (f"%{search_title}%",))
    else:
        cursor.execute("SELECT * FROM books")
    
    rows = cursor.fetchall()
    # Convert database rows into standard Python dictionaries for the web.
    books = [dict(row) for row in rows]
    conn.close()
    return books

# 4. THE HOME ROUTE (SERVES THE DASHBOARD)
# Logic: When you visit http://127.0.0.1:8000/, this sends back the HTML page.

@app.get("/")
def serve_home(request: Request):
    # Logic: We must pass 'request' as the first thing, 
    # then the template name, then the context.
    return templates.TemplateResponse(
        request, 
        "index.html", 
        {"request": request}
    )
# 5. THE DATA ROUTE (SERVES THE JSON)
# Logic: This is the API endpoint that our JavaScript 'fetch' calls.
@app.get("/books")
def display_books(title: str = None):
    books_list = get_data_from_db(title)
    return {"total_books": len(books_list), "data": books_list}