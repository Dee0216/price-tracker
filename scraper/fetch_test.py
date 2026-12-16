import requests
from bs4 import BeautifulSoup


def parse_books(html):
    soup = BeautifulSoup(html, "html.parser")
    articles = soup.find_all("article", class_="product_pod")
    books = []
    for b in articles:
        books.append({
            "title": b.h3.a["title"],
            "price": b.find("p", class_="price_color").text,
            "availability": b.find("p", class_="availability").text.strip(),
            "rating": b.find("p", class_="star-rating")["class"][1],
            "link": b.h3.a["href"]
        })
    return books








if __name__ == "__main__":

	url="https://books.toscrape.com"
	response  = requests.get(url,timeout=10)
	response.encoding="utf-8"
	books = parse_books(response.text)
	print(len(books))
	print(books[0])






