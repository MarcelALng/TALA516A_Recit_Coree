import json

with open("/Users/marcelalbertnguyen/development/TALA516A/presidential_speeches_texts.json", "r", encoding="utf-8") as f:
    speeches = json.load(f)

# Nombre total de discours
print(f"Nombre total de discours : {len(speeches)}")
paragraphs_all = [p for article in speeches for p in article["paragraphs"]]
print(f"Nombre total de paragraphes : {len(paragraphs_all)}")
lengths = [len(" ".join(article["paragraphs"])) for article in speeches]
print(f"Longueur moyenne des discours (caractères) : {sum(lengths)//len(lengths)}")

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation

paragraphs = [p for article in speeches for p in article["paragraphs"]]

vectorizer = CountVectorizer(stop_words='english', max_features=1000)
doc_term_matrix = vectorizer.fit_transform(paragraphs)

lda = LatentDirichletAllocation(n_components=5, random_state=42)
lda.fit(doc_term_matrix)

# Afficher les top mots par thème
vocab = vectorizer.get_feature_names_out()
for idx, topic in enumerate(lda.components_):
    top_words = [vocab[i] for i in topic.argsort()[-10:]]
    print(f"Thème {idx+1} : {' | '.join(top_words)}")

