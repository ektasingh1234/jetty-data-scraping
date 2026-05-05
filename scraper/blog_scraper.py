

import requests
from bs4 import BeautifulSoup
from datetime import datetime
from langdetect import detect
import json
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.tagging import generate_tags
from utils.chunking import chunk_text


BLOG_URLS = [
    "https://realpython.com/python-web-scraping-practical-introduction/",
    "https://www.cdc.gov/physical-activity-basics/benefits/?CDC_AAref_Val=https://www.cdc.gov/physicalactivity/basics/pa-health/index.htm",
    "https://machinelearningmastery.com/what-is-deep-learning/"
]

def scrape_blog(url):
    print(f"Scraping blog: {url}")
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')

        
        title = soup.find('title')
        title = title.text.strip() if title else "Unknown Title"
        
        author = "Unknown"
        author_tag = (
            soup.find('meta', {'name': 'author'}) or
            soup.find('meta', {'property': 'article:author'})
        )
        if author_tag and author_tag.get('content'):
            author = author_tag['content']

        
        published_date = "Unknown"
        date_tag = (
            soup.find('meta', {'property': 'article:published_time'}) or
            soup.find('meta', {'name': 'date'}) or
            soup.find('time')
        )
        if date_tag:
            published_date = date_tag.get('content') or date_tag.get('datetime') or date_tag.text.strip()

        
        paragraphs = soup.find_all('p')
        content = " ".join([p.get_text() for p in paragraphs])
        content = content.strip()

        
        try:
            language = detect(content) if content else "unknown"
        except:
            language = "unknown"

        
        tags = generate_tags(title + " " + content[:500])
        chunks = chunk_text(content)

        return {
            "source_url": url,
            "source_type": "blog",
            "author": author,
            "published_date": published_date,
            "language": language,
            "region": "Unknown",
            "topic_tags": tags,
            "trust_score": "",   
            "content_chunks": chunks
        }

    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return None


def scrape_all_blogs():
    results = []
    for url in BLOG_URLS:
        data = scrape_blog(url)
        if data:
            results.append(data)
    return results


if __name__ == "__main__":
    blogs = scrape_all_blogs()
    os.makedirs("output", exist_ok=True)
    with open("output/blogs.json", "w", encoding="utf-8") as f:
        json.dump(blogs, f, indent=4, ensure_ascii=False)
    print(" Blogs scraped and saved to output/blogs.json")