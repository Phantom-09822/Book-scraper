import re
from utils import convert_rating
from bs4 import BeautifulSoup
def parse_books(html):
    soup= BeautifulSoup(html,"lxml") #takes raw html and "parses" it using the lxml engine.Creates a "soup object" which is 
    #a searchable tree of the whole webpage,

    books=[] #list to store books we find
    articles = soup.find_all("article", class_="product_pod") #looks for every <article> tag that has css class product_pod
    #loop for extracting data
    for article in articles: 
        title = article.h3.a["title"] #goes inside <h3> tag, finds the <a>, and grabs the title attribute
        price_text = article.find("p", class_="price_color").text #finds the paragraph <p> with the class price_color and gets the text
        # price = float(price_text.replace("$","").strip()) #removes the "$" symbol,strips the extra spaces and converts into decimal number
        price= float(re.search(r'\d+\.\d+', price_text).group())
        # get availability text and remove extra whitespace
        availability = article.find("p",class_="instock availability").text.strip()

        #get the list of CSS classes (e.g., ["star-rating", "Three"])
        rating_class = article.find("p", class_= "star-rating")["class"]
        rating = convert_rating(rating_class)

        #get the link to the book's detail page
        link = article.h3.a["href"]

        #bundle data into a dictionary and add to the main list
        rating_class = article.find("p", class_="star-rating")["class"]
        rating = convert_rating(rating_class)
        

        #get the link to the book's detail page
        link = article.h3.a["href"]

        #bundle data into a dictionary and add to the maiin list 
        books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "availability":availability,
            "url": link
        })

        return books
    
def convert_rating(classes):
        #map words to numbers for easier sorting later
    ratings= {"One": 1, "Two":2, "Three":3,"Four":4,"Five":5}

        #check which class name matches our map
    for cls in classes:
        if cls in ratings:
            return ratings[cls]
        return 0
    
def get_next_page(html):
    soup= BeautifulSoup(html, "lxml")
    #find the <li> tag that has the class "next"
    #we need to print the details of not just one page but the entire pages/website 
    next_button = soup.find("li", class_="next")
    
    #check if the button actually exists
    if next_button:
        #grab the 'href' from the <a> tag inside it
        return next_button.a["href"]
    #if there is no next button return none
    return None


"""
steps--->
1> convert html->object-->beautifulsoup(html,"lxml")
2> find all books-->articles=soup.find_all
3> extract title
4>extract price
5> extract availability
6>extract rating
7>extract link
8>find next page
-->The Link (.a): Once we are inside that <li>, we look for the <a> tag (the actual clickable link). 
Writing .a is a shortcut in BeautifulSoup to say:
"Find the first <a> tag inside this specific container."

"""
        
