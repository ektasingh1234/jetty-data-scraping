import json
import os
from scraper.blog_scraper import scrape_all_blogs
from scraper.youtube_scraper import scrape_all_youtube
from scraper.pubmed_scraper import scrape_all_pubmed
from scoring.trust_score import calculate_trust_score


def get_data_quality(source):
    missing = 0

    if not source.get("author"):
        missing += 1
    if not source.get("published_date"):
        missing += 1
    if not source.get("content_chunks"):
        missing += 1

    if missing == 0:
        return "high"
    elif missing == 1:
        return "medium"
    else:
        return "low"



def add_trust_scores(sources):
    
    for source in sources:
        score_result = calculate_trust_score(source)

        # score
        source["trust_score"] = score_result["final_score"]

        #  breakdown
        source["trust_breakdown"] = score_result["breakdown"]

        #  TRUST EXPLANATION
        explanation = []

        b = score_result["breakdown"]

        if b["domain_authority"] >= 0.2:
            explanation.append("High domain authority")

        if b["recency"] >= 0.15:
            explanation.append("Recent content")

        if b["medical_disclaimer"] > 0:
            explanation.append("Medical disclaimer present")

        if b["author_credibility"] >= 0.2:
            explanation.append("Trusted author/source")

        if not explanation:
            explanation.append("Limited reliability signals")

        source["trust_explanation"] = ", ".join(explanation)

        #  DATA QUALITY
        source["data_quality"] = get_data_quality(source)

    return sources



def save_json(data, filename):
    os.makedirs("output", exist_ok=True)
    
    with open(f"output/{filename}", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    
    print(f" Saved: output/{filename}")


def main():
    print("\n Starting scraping pipeline...\n")
    
    print(" Scraping blogs...")
    blogs = scrape_all_blogs()

    print("\n Scraping YouTube videos...")
    youtube = scrape_all_youtube()

    print("\n Fetching PubMed article...")
    pubmed = scrape_all_pubmed()

    print("\n Calculating trust scores...")
    blogs   = add_trust_scores(blogs)
    youtube = add_trust_scores(youtube)
    pubmed  = add_trust_scores(pubmed)

    # Save individual files
    save_json(blogs,   "blogs.json")
    save_json(youtube, "youtube.json")
    save_json(pubmed,  "pubmed.json")

    # Combined dataset
    all_data = blogs + youtube + pubmed
    save_json(all_data, "scraped_data.json")

    print("\n Pipeline complete! Check output/ folder.")


if __name__ == "__main__":
    main()