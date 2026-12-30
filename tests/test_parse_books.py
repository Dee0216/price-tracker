from parse_books import parse_books

PAGE_URL = "https://books.toscrape.com/catalogue/page-2.html"

SAMPLE_HTML = """
<html><body>
<article class="product_pod">
  <p class="star-rating Three"></p>
  <h3><a href="a-light-in-the-attic_1000/index.html"
         title="A Light in the Attic">A Light in the ...</a></h3>
  <div class="product_price">
    <p class="price_color">£51.77</p>
    <p class="instock availability"><i class="icon-ok"></i> In stock </p>
  </div>
</article>
<article class="product_pod">
  <p class="star-rating One"></p>
  <h3><a href="tipping-the-velvet_999/index.html"
         title="Tipping the Velvet">Tipping the ...</a></h3>
  <div class="product_price">
    <p class="price_color">£53.74</p>
    <p class="instock availability"><i class="icon-ok"></i> In stock </p>
  </div>
</article>
</body></html>
"""


def test_parse_books_returns_one_dict_per_article():
    books = parse_books(SAMPLE_HTML, PAGE_URL)
    assert len(books) == 2


def test_parse_books_extracts_fields():
    book = parse_books(SAMPLE_HTML, PAGE_URL)[0]
    assert book["title"] == "A Light in the Attic"
    assert book["price"] == "£51.77"
    assert book["availability"] == "In stock"
    assert book["rating"] == "Three"


def test_parse_books_builds_full_url():
    book = parse_books(SAMPLE_HTML, PAGE_URL)[0]
    assert book["url"] == (
        "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    )


def test_parse_books_empty_page():
    assert parse_books("<html></html>", PAGE_URL) == []