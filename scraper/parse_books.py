from urllib.parse import urljoin

from bs4 import BeautifulSoup


def parse_books(html, page_url):
    soup = BeautifulSoup(html, "html.parser")
    articles = soup.find_all("article", class_="product_pod")

    books = []
    for b in articles:
        relative_link = b.h3.a["href"]
        books.append({
            "title": b.h3.a["title"],
            "price": b.find("p", class_="price_color").text,
            "availability": b.find("p", class_="availability").text.strip(),
            "rating": b.find("p", class_="star-rating")["class"][1],
            "url": urljoin(page_url, relative_link),
        })
    return books