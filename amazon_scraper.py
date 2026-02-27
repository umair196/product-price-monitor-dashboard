from selenium import webdriver
from selenium.webdriver.common.by import By
from database.db import insert_product, insert_price
import time

def scrape_amazon(url):

    driver = webdriver.Chrome()
    driver.get(url)
    time.sleep(5)

    products = driver.find_elements(By.CSS_SELECTOR, ".s-result-item")

    for product in products[:5]:
        try:
            name = product.find_element(By.TAG_NAME, "h2").text
            price = product.find_element(By.CLASS_NAME, "a-price-whole").text.replace(",", "")
            price = float(price)

            insert_product(name, "Amazon")
            insert_price(name, "Amazon", price)

        except:
            continue

    driver.quit()