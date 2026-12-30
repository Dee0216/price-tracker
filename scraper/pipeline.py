import logging
from clean import clean_books
from db import get_connection, init_db, save_books
from scrape_all import scrape_all



def run_pipeline(max_pages=50):
    logging.info("Pipeline started")
    
    books = scrape_all(max_pages=max_pages)
    if not books:
        logging.error("Pipeline aborted : No books were scraped")
        return
    
    df = clean_books(books)
    conn = get_connection()
    try:
        init_db(conn)
        save_books(conn, df)
    finally:
        conn.close()
        
    logging.info("Pipeline finished : saved %s books",len(df))



if __name__ == "__main__":
	run_pipeline(max_pages=2)
	
	