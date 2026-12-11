
import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("span", class_="text")

print("Web Scraper - Quotes\n")

with open("quotes.txt", "w", encoding="utf-8") as file:
    for i, quote in enumerate(quotes, start=1):
        print(f"{i}. {quote.text}")
        file.write(f"{i}. {quote.text}\n")

print("\nQuotes saved successfully!")
