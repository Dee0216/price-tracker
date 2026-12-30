import pandas as pd

RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def clean_books(books):
    df = pd.DataFrame(books)

    df["price"] = df["price"].str.extract(r"(\d+\.\d+)")[0].astype(float)
    df["rating"] = df["rating"].map(RATING_MAP)
    df["in_stock"] = df["availability"].str.contains("In stock")
    df = df.drop(columns=["availability"])

    df = df.dropna(subset=["title", "price", "url"])
    df = df[df["price"] > 0]

    df = df.drop_duplicates(subset="url")
    df["scraped_at"] = pd.Timestamp.now()
    
    

    return df


if __name__ == "__main__":
    from scrape_all import scrape_all

    df = clean_books(scrape_all(max_pages=3))
    print(df.head())
    print(df.dtypes)
    print(len(df))