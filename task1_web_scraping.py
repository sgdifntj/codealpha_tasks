import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "http://books.toscrape.com/"

response = requests.get(url)

if response.status_code == 200:
    print("Website successfully connected!")

    soup = BeautifulSoup(response.content, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    books_data = []

    for book in books:

        title = book.h3.a["title"]
   
        price = book.find("p", class_="price_color").text
      
        rating_class = book.find("p", class_="star-rating")["class"]
        rating = rating_class[1] 
      
        books_data.append({
            "Book Title": title,
            "Price": price,
            "Rating": rating
        })

    df = pd.DataFrame(books_data)
 
    df.to_csv("books_data.csv", index=False)
    
    print("Scraping Complete! Data saved to 'books_data.csv'")
    print(df.head()) 

else:
    print("Failed to retrieve the webpage.")    