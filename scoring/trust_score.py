

from datetime import datetime


TRUSTED_AUTHORS = [
    "nature", "who", "cdc", "nih", "pubmed", "harvard", "stanford",
    "mit", "oxford", "lancet", "bmj", "healthline", "mayo clinic",
    "3blue1brown", "towards data science", "machine learning mastery"
]


HIGH_AUTHORITY_DOMAINS = [
    
    "pubmed.ncbi.nlm.nih.gov", "nature.com", "who.int", "cdc.gov",
    "healthline.com", "towardsdatascience.com", "machinelearningmastery.com",
    "youtube.com", "arxiv.org", "springer.com",
    "realpython.com"   
]



SPAM_DOMAINS = [
    "blogspot.com", "wix.com", "weebly.com", "wordpress.free.com"
]


MEDICAL_DISCLAIMER_KEYWORDS = [
    "consult a doctor", "medical advice", "consult your physician",
    "not a substitute", "healthcare professional", "seek medical"
]


def calculate_author_credibility(author, source_url):
    
    if not author or author.lower() == "unknown":
        return 0.05 

    author_lower = author.lower()
    for trusted in TRUSTED_AUTHORS:
        if trusted in author_lower:
            return 0.3  

    return 0.15  


def calculate_domain_authority(source_url):
    
    url_lower = source_url.lower()

    for spam in SPAM_DOMAINS:
        if spam in url_lower:
            return 0.0  

    for domain in HIGH_AUTHORITY_DOMAINS:
        if domain in url_lower:
            return 0.25  

    return 0.10  


def calculate_recency(published_date):
    
    if not published_date or published_date.lower() == "unknown":
        return 0.05  

    try:
        
        for fmt in ("%Y-%m-%d", "%Y %b %d", "%Y", "%d-%m-%Y", "%B %d, %Y"):
            try:
                pub_date = datetime.strptime(published_date[:10], fmt[:len(published_date[:10])])
                break
            except:
                continue
        else:
            return 0.05

        days_old = (datetime.now() - pub_date).days

        if days_old <= 180:       
            return 0.20
        elif days_old <= 365:     
            return 0.15
        elif days_old <= 730:     
            return 0.10
        elif days_old <= 1825:   
            return 0.05
        else:
            return 0.02           

    except Exception:
        return 0.05


def calculate_medical_disclaimer(content_chunks, source_type):
    
    if source_type == "pubmed":
        return 0.15  

    full_content = " ".join(content_chunks).lower()
    for keyword in MEDICAL_DISCLAIMER_KEYWORDS:
        if keyword in full_content:
            return 0.15  

    return 0.0  


def calculate_citation_count(source_type):
    
    if source_type == "pubmed":
        return 0.10
    elif source_type == "blog":
        return 0.05
    elif source_type == "youtube":
        return 0.03
    return 0.0


def calculate_trust_score(source):
    
    author_score      = calculate_author_credibility(
                            source.get("author", ""),
                            source.get("source_url", "")
                        )

    domain_score      = calculate_domain_authority(
                            source.get("source_url", "")
                        )

    recency_score     = calculate_recency(
                            source.get("published_date", "")
                        )

    disclaimer_score  = calculate_medical_disclaimer(
                            source.get("content_chunks", []),
                            source.get("source_type", "")
                        )

    citation_score    = calculate_citation_count(
                            source.get("source_type", "")
                        )

    
    total = (
        author_score +
        domain_score +
        recency_score +
        disclaimer_score +
        citation_score
    )

    
    final_score = round(min(max(total, 0.0), 1.0), 2)

    return {
        "final_score": final_score,
        "breakdown": {
            "author_credibility": author_score,
            "domain_authority": domain_score,
            "recency": recency_score,
            "medical_disclaimer": disclaimer_score,
            "citation_count": citation_score
        }
    }