import requests
from bs4 import BeautifulSoup
import urllib3

# Изключваме предупрежденията при skip_ssl_verify=True
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def scrape_competitor_prices(url, skip_ssl_verify=True):
    """
    Scrapes product names and prices from a WooCommerce shop page.
    skip_ssl_verify=True -> игнорира SSL грешки (за тестови сайтове с изтекъл сертификат)
    """
    try:
        response = requests.get(url, timeout=10, verify=not skip_ssl_verify)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        products = []
        for item in soup.select(".product"):
            name_tag = item.select_one(".woocommerce-loop-product__title")
            price_tag = item.select_one(".price")

            if not name_tag or not price_tag:
                continue

            name = name_tag.get_text(strip=True)

            # Handle nested price structure
            price_inner = price_tag.select_one(".woocommerce-Price-amount")
            raw_price = price_inner.get_text(strip=True) if price_inner else price_tag.get_text(strip=True)

            try:
                price = float(raw_price.replace("$", "").replace(",", "").strip())
            except ValueError:
                price = None

            products.append({"name": name, "price": price})

        print(f"[INFO] Scraped {len(products)} products from {url}")
        return products

    except Exception as e:
        print(f"[ERROR] Failed to scrape {url}: {e}")
        return []