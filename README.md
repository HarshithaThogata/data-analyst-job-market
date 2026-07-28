# India Data Analyst & Data Science Job Market Explorer

## Problem Statement
Instead of guessing what skills the Indian data analytics job market actually wants, I collected and analyzed 19,339 real job postings scraped from Naukri.com to find real patterns in required skills, salary transparency, experience expectations, and hiring hotspots.

## Data Source
- 19,339 job postings for Data Science/Data Analytics roles in India, sourced from a Naukri.com scrape (via Kaggle)
- Fields used: Job Title, Company Name, Experience Required, Package, Location, Skills

## Method
1. **Cleaning**: Parsed messy text fields — salary ranges (e.g. "10-18 Lacs PA"), experience ranges (e.g. "3-5 Yrs"), and skill keywords extracted from free-text skill lists.
2. **Database**: Loaded cleaned data into SQLite for structured querying (skill counts, salary aggregation, location breakdowns).
3. **Analysis**: Used Python (pandas, matplotlib, seaborn) to quantify skill demand, salary distribution, and top hiring locations.
4. **Dashboard**: Built an interactive Streamlit app to explore the data by location in real time.

## Key Findings
- **SQL is the most in-demand skill**, appearing in 3,595 of 19,339 postings (~18.6%) — more than Python (1,618) or Excel (1,612).
- **Only ~7.7% of postings disclose salary** (1,491 of 19,339) — a real and notable pay-transparency gap in the Indian job market, not a data error.
- **Among disclosed salaries**, the median is ₹10.5 Lacs PA (mean ₹13.6L, range ₹1.1L–₹82.5L).
- **Bangalore dominates hiring** with 3,963 postings — more than 2x the next closest city (Hyderabad, 1,600).
- **Median required experience is 3 years**, with most postings expecting 2–5 years.
![Dashboard Screenshot](screenshots/dashboard.png)
## Limitations
- Salary and skill extraction rely on keyword matching against free text — this can undercount skills mentioned in non-standard phrasing.
- The dataset reflects one scrape snapshot, not real-time market conditions.
- Salary comparisons only reflect the ~7.7% of postings that disclosed pay — likely not representative of the full market.

## Tech Stack
Python (pandas, matplotlib, seaborn), SQLite, Streamlit

## How to Run
```bash
pip install -r requirements.txt
python clean_data.py
python load_db.py
python analysis.py
streamlit run app.py
```

## Future Improvements
- Automate weekly re-scraping to track how skill demand shifts over time
- Use NLP (not just keyword match) for more accurate skill extraction
- Add salary prediction model based on skills + experience + location