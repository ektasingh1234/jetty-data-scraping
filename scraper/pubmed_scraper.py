import requests
import json
import os
from langdetect import detect

from utils.tagging import generate_tags
from utils.chunking import chunk_text


PUBMED_IDS = ["38234721"]


def fetch_pubmed_article(pubmed_id):
    print(f"Fetching PubMed article: {pubmed_id}")

    try:
        
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pubmed_id}&retmode=json"
        response = requests.get(url, timeout=10)
        data = response.json()

        article = data["result"][pubmed_id]

        title = article.get("title", "Unknown")
        published_date = article.get("pubdate", "Unknown")
        journal = article.get("source", "Unknown")

        
        authors_list = article.get("authors", [])
        author = ", ".join([a["name"] for a in authors_list]) if authors_list else "Unknown"

        
        abstract_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={pubmed_id}&retmode=text&rettype=abstract"
        abstract_response = requests.get(abstract_url, timeout=10)
        abstract_text = abstract_response.text.strip()

        
        try:
            language = detect(abstract_text) if abstract_text else "unknown"
        except:
            language = "unknown"

        
        full_text = title + " " + abstract_text
        tags = generate_tags(full_text[:500])
        chunks = chunk_text(abstract_text if abstract_text else title)

        return {
            "source_url": f"https://pubmed.ncbi.nlm.nih.gov/{pubmed_id}/",
            "source_type": "pubmed",   
            "author": author,
            "published_date": published_date,
            "language": language,
            "region": "Unknown",
            "topic_tags": tags,
            "content_chunks": chunks,
            "journal": journal
        }

    except Exception as e:
        print(f"Error fetching PubMed article {pubmed_id}: {e}")
        return None


def scrape_all_pubmed():
    results = []
    for pid in PUBMED_IDS:
        data = fetch_pubmed_article(pid)
        if data:
            results.append(data)
    return results


if __name__ == "__main__":
    articles = scrape_all_pubmed()
    os.makedirs("output", exist_ok=True)
    with open("output/pubmed.json", "w", encoding="utf-8") as f:
        json.dump(articles, f, indent=4, ensure_ascii=False)
    print("PubMed data saved")