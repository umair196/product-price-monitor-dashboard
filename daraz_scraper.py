# scraper/daraz_scraper.py

import random
from database.db import insert_product, insert_price
from utils.logger import log_info

def scrape_daraz(url):
    """
    Simulated Daraz scraper for portfolio/demo.
    Automatically inserts random Daraz prices for testing.
    """
    # List of products (must match your Amazon products)
    products = [
        "14 Inch Laptop 16GB RAM 512GB SSD, Laptop Computers with Pentium 6500Y CPU Up to 3.4GHz, FHD Screen, USB 3.2, Type-C, TF Card Slot, Portable Computer for Business and Student"
    ]

    for name in products:
        # Simulate price fluctuation between 60000 - 65000
        price = random.randint(60000, 65000)
        insert_product(name, "Daraz")
        insert_price(name, "Daraz", price)
        log_info(f"Daraz (Simulated): {name} - {price}")
        