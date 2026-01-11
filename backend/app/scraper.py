import requests
from bs4 import BeautifulSoup

def scrape_wikipedia(url: str):
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find("h1").text

    # Extract first few paragraphs
    paragraphs = soup.select("p")
    content = " ".join(p.text for p in paragraphs[:10])

    # Extract sections
    sections = [h.text for h in soup.select("h2 span.mw-headline")]

    return {
        "title": title,
        "text": content,
        "sections": sections,
        "raw_html": response.text
    }
