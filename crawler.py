import requests
from parser import parse_books, get_next_page 
#importing the function we just made
def start_crawling(base_url):
    current_url= base_url
    all_books=[]
    
    while current_url:
        print(f"Scraping:{current_url}")
        #get the page content
        response= requests.get(current_url)
        #extract books from this page
        page_books= parse_books(response.text)
        all_books.extend(page_books)
        #adds this page's books to our big list
        
        #finding the 'next' page link
        next_rel_link = get_next_page(response.text)
        
        if next_rel_link:
            #we need to fix the URL because the link is relative
            #this 'glues' the base URL to the new link
            if "catalogue/" in next_rel_link:
                current_url= "https://books.toscrape.com/"+ next_rel_link
            else:
                current_url= "https://books.toscrape.com/catalogue/" + next_rel_link
        else:
            current_url= None #this breaks the loop
            
    return all_books        
        
    