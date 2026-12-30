import pandas as pd

from clean import clean_books


def make_book(**overrides):
    book = {
        "title": "A Book",
        "price": "£10.50",
        "availability": "In stock",
        "rating": "Four",
        "url": "https://example.com/a-book",
    }
    book.update(overrides)
    return book


def test_price_becomes_float():
    df = clean_books([make_book(price="£51.77")])
    assert df.loc[0, "price"] == 51.77


def test_rating_becomes_number():
    df = clean_books([make_book(rating="Three")])
    assert df.loc[0, "rating"] == 3


def test_in_stock_is_boolean():
    df = clean_books([
        make_book(url="https://example.com/1", availability="In stock"),
        make_book(url="https://example.com/2", availability="Out of stock"),
    ])
    assert list(df["in_stock"]) == [True, False]


def test_duplicates_are_removed():
    df = clean_books([make_book(), make_book()])
    assert len(df) == 1


def test_zero_price_rows_are_dropped():
    df = clean_books([
        make_book(url="https://example.com/1", price="£0.00"),
        make_book(url="https://example.com/2", price="£5.00"),
    ])
    assert len(df) == 1
    assert df.loc[df.index[0], "price"] == 5.0