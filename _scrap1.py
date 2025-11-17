import requests
from bs4 import BeautifulSoup
import re
import json

base_url = "https://www.korea.net/Government/Briefing-Room/Presidential-Speeches"
params_template = {
    "categoryId": "111",
    "language": "A020101",
    "pageIndex": 1  # à incrémenter
}

articles = []
max_pages = 15  # À adapter selon la pagination réelle

for page in range(1, max_pages+1):
    params = params_template.copy()
    params["pageIndex"] = page
    response = requests.get(base_url, params=params)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    for a in soup.find_all("a", href=True):
        href = a['href']
        if (
            href.startswith("javascript:contentView")
            and "/Government/Briefing-Room/Presidential-Speeches" in href
        ):
            title = a.get_text(strip=True)
            if title:
                match = re.search(r"'(\d+)'", href)
                if match:
                    article_id = match.group(1)
                    article_url = (
                        f"https://www.korea.net/Government/Briefing-Room/Presidential-Speeches/view?articleId={article_id}"
                    )
                    articles.append({
                        "title": title,
                        "url": article_url
                    })
    print(f"Page {page} OK ({len(articles)} articles cumulés)")

# Sauvegarde finale de tous les liens trouvés
with open("presidential_speeches_links_allpages.json", "w", encoding="utf-8") as f:
    json.dump(articles, f, ensure_ascii=False, indent=2)

print("Fichier presidential_speeches_links_allpages.json créé avec succès !")