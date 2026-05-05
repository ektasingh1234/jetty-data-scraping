KEYWORDS = {
    "AI": [
        "artificial intelligence", "ai", "machine learning", "deep learning",
        "neural network", "nlp", "computer vision"
    ],

    "Healthcare": [
        "health", "medical", "medicine", "clinical", "patient",
        "hospital", "disease", "wellness", "fitness", "exercise", "yoga"
    ],

    "Data Science": [
        "data", "scraping", "web scraping", "dataset", "pipeline",
        "analytics", "visualization", "data analysis"
    ],

    "Research": [
        "study", "research", "journal", "pubmed", "abstract",
        "citation", "paper", "publication"
    ],

    "YouTube": [
        "video", "channel", "transcript", "subscribe",
        "views", "watch", "like", "comment"
    ],

    "Technology": [
        "software", "python", "code", "algorithm",
        "automation", "tool", "programming", "development"
    ]
}

def generate_tags(text):
    text_lower = text.lower()
    tags = []

    for tag, keywords in KEYWORDS.items():
        for keyword in keywords:
            if keyword in text_lower:
                tags.append(tag)
                break  

    return list(set(tags)) 