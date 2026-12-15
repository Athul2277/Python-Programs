
import requests
from bs4 import BeautifulSoup

url = "https://example.com/product"
response = requests.get(url, timeout=10)
response.raise_for_status()
soup = BeautifulSoup(response.text, "html.parser")
price = soup.select_one(".product-price")
if price:
    print("Current product price:", price.get_text(strip=True))
else:
    print("Price element not found")
