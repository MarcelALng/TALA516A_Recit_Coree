import requests
from bs4 import BeautifulSoup
import json
import time

with open("presidential_speeches_links_allpages.json", "r", encoding="utf-8") as f:
    articles = json.load(f)

'''
articles_per_page = 10
num_pages = 2
articles = articles[:articles_per_page * num_pages]
'''
results = []
AD_PHRASES = [
    "Lee gov't's APEC strategy shows power of pragmatic diplomacy"
]

for article in articles:
    url = article["url"]
    title = article["title"]
    print(f"Scraping: {title}")
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # Récupérer les paragraphes pertinents, sans la publicité
        paragraphs = [
            p.get_text(strip=True)
            for p in soup.find_all("p")
            if p.get_text(strip=True) and p.get_text(strip=True) not in AD_PHRASES
        ]

        results.append({
            "title": title,
            "paragraphs": paragraphs
        })
        time.sleep(1)

    except Exception as e:
        print(f"Erreur sur {title}: {e}")

with open("presidential_speeches_texts.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print("Fichier presidential_speeches_texts.json créé avec succès !")