

import json
import os
import sys
from youtube_transcript_api import YouTubeTranscriptApi
import requests
from langdetect import detect

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.tagging import generate_tags
from utils.chunking import chunk_text


YOUTUBE_VIDEOS = [
    "https://www.youtube.com/watch?v=aircAruvnKk",  
    "https://www.youtube.com/watch?v=ukzFI9rgwfU",  
]

def get_video_id(url):
    
    if "v=" in url:
        return url.split("v=")[-1].split("&")[0]
    return None

def scrape_youtube(url):
    print(f"Scraping YouTube: {url}")
    try:
        video_id = get_video_id(url)
        if not video_id:
            print("Invalid YouTube URL")
            return None

        
        try:
            transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
            transcript_text = " ".join([t['text'] for t in transcript_list])
        except Exception:
            transcript_text = "Transcript not available"

        
        oembed_url = f"https://www.youtube.com/oembed?url={url}&format=json"
        response = requests.get(oembed_url, timeout=10)
        meta = response.json() if response.status_code == 200 else {}

        title = meta.get("title", "Unknown Title")
        author = meta.get("author_name", "Unknown Channel")

        
        try:
            language = detect(transcript_text) if transcript_text != "Transcript not available" else "unknown"
        except:
            language = "unknown"

        
        tags = generate_tags(title + " " + transcript_text[:500])
        chunks = chunk_text(transcript_text)

        return {
            "source_url": url,
            "source_type": "youtube",
            "author": author,
            "published_date": "Unknown",  
            "region": "Unknown",
            "topic_tags": tags,
            "trust_score": "", 
            "content_chunks": chunks
        }

    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return None


def scrape_all_youtube():
    results = []
    for url in YOUTUBE_VIDEOS:
        data = scrape_youtube(url)
        if data:
            results.append(data)
    return results


if __name__ == "__main__":
    videos = scrape_all_youtube()
    os.makedirs("output", exist_ok=True)
    with open("output/youtube.json", "w", encoding="utf-8") as f:
        json.dump(videos, f, indent=4, ensure_ascii=False)
    print(" YouTube videos scraped and saved to output/youtube.json")