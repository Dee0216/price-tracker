import logging
import time

import requests

from parse_books import parse_books

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    filename="scraper.log",
)


def fetch_page(session, url):
    try:
        response = session.get(url, timeout=10)
        response.raise_for_status()
        response.encoding = "utf-8"
        return response
    except requests.RequestException as error:
        logging.error("Failed to fetch %s: %s", url, error)
        return None
    
    
def scrape_all(max_pages=50):
    session = requests.Session()
    session.headers.update({
        "User-Agent": "price-tracker-learning-project (your-email@example.com)"
    })

    all_books = []
    for page in range(1, max_pages + 1):
        page_url = BASE_URL.format(page)
        response = fetch_page(session, page_url)

        if response is None:
            continue

        books = parse_books(response.text, page_url)
        all_books.extend(books)
        logging.info("Page %s: scraped %s books", page, len(books))

        time.sleep(1)

    return all_books


if __name__ == "__main__":
    books = scrape_all(max_pages=50)
    print(len(books))
    print(books[-1])