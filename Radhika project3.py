import requests from bs4
import Beautifulsoup

url = "https://example.com"
response = requests.get(url)
print(response.text)

response.raise_for_status() 

soup = BeautifulSoup(response.text, "html.parser")

headlines = soup.find_all("h2")

headline_list = [headline.get_text(strip=True) for headline in headlines if headline.get_text(strip=True)]

filename = "headlines.txt"

with open(filename, "w", encoding="utf-8") as file:
    for i, headline in enumerate(headline_list, start=1):
        file.write(f"{i}. {headline}\n")

print(f"{len(headline_list)} headlines saved to '{filename}'!")
print("\nTop Headlines:\n" + "-"*50)
with open(filename, "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
