import time
import json
import pandas as pd
import requests
from bs4 import BeautifulSoup

def scrape_job_listings():
    # Target Scraping Directory / Practice Site
    url = "https://realpython.github.io/fake-jobs/"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
    }

    print("Fetching job listings...")
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"Failed to retrieve page. Status Code: {response.status_code}")
        return

    soup = BeautifulSoup(response.content, "html.parser")
    results = soup.find(id="ResultsContainer")
    job_cards = results.find_all("div", class_="card-content")

    jobs_data = []

    for card in job_cards:
        title_elem = card.find("h2", class_="title")
        company_elem = card.find("h3", class_="company")
        location_elem = card.find("p", class_="location")
        date_elem = card.find("time")
        
        # Extract direct application link
        links = card.find_all("a")
        apply_link = links[1]["href"] if len(links) > 1 else "N/A"

        # Data Cleaning
        title = title_elem.text.strip() if title_elem else "N/A"
        company = company_elem.text.strip() if company_elem else "N/A"
        location = location_elem.text.strip() if location_elem else "N/A"
        date_posted = date_elem.text.strip() if date_elem else "N/A"

        jobs_data.append({
            "Job Title": title,
            "Company": company,
            "Location": location,
            "Posted Date": date_posted,
            "Apply Link": apply_link
        })

    print(f"Successfully scraped {len(jobs_data)} job postings!")

    # 1. Export to CSV using Pandas
    df = pd.DataFrame(jobs_data)
    df.to_csv("jobs_data.csv", index=False, encoding="utf-8-sig")
    print("Exported data to 'jobs_data.csv'.")

    # 2. Export to JSON
    with open("jobs_data.json", "w", encoding="utf-8") as f:
        json.dump(jobs_data, f, indent=4, ensure_ascii=False)
    print("Exported data to 'jobs_data.json'.")

if __name__ == "__main__":
    scrape_job_listings()