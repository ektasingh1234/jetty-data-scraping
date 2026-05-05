#  Data Scraping & Trust Score System
### Multi-Source Reliability Scoring Pipeline (Blogs • YouTube • PubMed)

---

##  Overview
This project implements a **multi-source data ingestion and reliability scoring pipeline** designed for AI-driven applications.

It collects data from multiple sources, extracts structured metadata, evaluates trustworthiness using a custom scoring system, and visualizes results in an interactive dashboard.

---

##  Live Demo
Run the dashboard locally to explore results:

http://localhost:8000/report.html

---

##  Objective
To simulate a real-world system that:
- Aggregates data from multiple sources  
- Extracts and structures metadata  
- Computes a trust score  
- Provides explainable outputs for analysis  

---

##  Data Sources
The system collects data from:

-  Blogs (technical & health articles)  
-  YouTube (educational videos)  
-  PubMed (research papers)  

---

## System Architecture

Scrapers → Processing → Tagging → Trust Scoring → JSON Output → Dashboard

---

##  Pipeline Workflow

### 1. Data Scraping
- Extracts:
  - Author  
  - Publication date  
  - Content  
  - Source URL  

### 2. Data Processing
- Language detection  
- Text chunking  
- Metadata cleaning  

### 3. Tagging System
Assigns tags like:
- AI  
- Healthcare  
- Data Science  
- Research  
- Technology  

### 4. Trust Score Calculation

Each source is evaluated based on:

- Author Credibility  
- Domain Authority  
- Recency  
- Citation Count  
- Medical Disclaimer  

---

##  Trust Score Formula

Trust Score =  
Author Score + Domain Score + Recency + Citation + Disclaimer  

(Score range: 0 to 1)

---

##  Output

### Dataset
- scraped_data.json → combined dataset  
- blogs.json  
- youtube.json  
- pubmed.json  

### Dashboard
- report.html  

Includes:
- Source cards  
- Trust scores  
- Bar chart visualization  
- Detailed breakdown table  

---

##  Dashboard Features

- Color-coded trust scores  
- 🟢 High / 🟡 Medium / 🔴 Low indicators  
- Clickable source links  
- Topic tags  
- Visual comparison chart  

---

##  How to Run

Install dependencies:

pip install -r requirements.txt

Run pipeline:

python main.py

Start server:

cd output  
python -m http.server 8000  

Open in browser:

http://localhost:8000/report.html

---

## Project Structure

jetty_assignment/

├── scraper/  
│   ├── blog_scraper.py  
│   ├── youtube_scraper.py  
│   └── pubmed_scraper.py  

├── scoring/  
│   └── trust_score.py  

├── utils/  
│   ├── tagging.py  
│   └── chunking.py  

├── output/  
│   ├── scraped_data.json  
│   ├── blogs.json  
│   ├── youtube.json  
│   ├── pubmed.json  
│   └── report.html  

├── main.py  
├── requirements.txt  
└── README.md  

---

## Unique Highlights

- Multi-source data ingestion  
- Explainable trust scoring  
- Clean and interactive dashboard  
- Real-world reliability logic  
- Modular pipeline design  

---

## Future Improvements

- Add more sources (news APIs, research APIs)  
- Improve tagging using NLP  
- Machine learning-based trust scoring  
- Deploy as API  

---

##  Submission

GitHub Repository:  
https://github.com/ektasingh1234/jetty-data-scraping  

---

##  Built By
Ekta Singh • Data Reliability & AI Systems
