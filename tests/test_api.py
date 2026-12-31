import pandas as pd
import pytest

import api
from db import get_connection, init_db, save_books


@pytest.fixture
def client(tmp_path, monkeypatch):
    db_path = tmp_path / "test.db"

    conn = get_connection(db_path)
    init_db(conn)
    save_books(conn, pd.DataFrame([{
        "title": "A Book",
        "url": "https://example.com/a-book",
        "price": 10.5,
        "rating": 4,
        "in_stock": True,
        "scraped_at": pd.Timestamp("2026-01-01"),
    }]))
    conn.close()

    monkeypatch.setattr(api, "get_connection", lambda: get_connection(db_path))
    return api.app.test_client()




def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_list_books(client):
    data = client.get("/books").get_json()
    assert data["count"] == 1
    assert data["results"][0]["title"] == "A Book"


def test_price_filter(client):
    data = client.get("/books?max_price=5").get_json()
    assert data["count"] == 0


def test_missing_book_gives_404(client):
    response = client.get("/books/999")
    assert response.status_code == 404


def test_stats(client):
    data = client.get("/stats").get_json()
    assert data["total_books"] == 1
    assert data["average_price"] == 10.5