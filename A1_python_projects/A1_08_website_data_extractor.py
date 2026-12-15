r"""Python Zero-to-Practice | A1 Python projects | Lesson 08: 08. Website Data Extractor

Extract headings and links from a webpage and save them as structured CSV
data.

Run:  python A1_08_website_data_extractor.py

Expected output:
    Example output:
    Fetching real website content from: https://quotes.toscrape.com
    Successfully saved 67 rows to real_page_data.csv!
    (followed by the first 15 rows of the file)
"""

# pip install requests beautifulsoup4
import csv
import requests
from bs4 import BeautifulSoup

# Target a real, small public website designed for testing scraping
url = "https://quotes.toscrape.com"
print(f"Fetching real website content from: {url}")

# try/except catches problems such as no internet, so the program does not crash
try:
    # Download the web page
    response = requests.get(url, timeout=10)

    # Status code 200 means the page loaded successfully
    if response.status_code == 200:
        # response.text is the raw HTML; BeautifulSoup makes it searchable
        html = response.text
        soup = BeautifulSoup(html, "html.parser")

        # Collect findings
        rows = []

        # Target headings (h1, h2, h3)
        for heading in soup.find_all(["h1", "h2", "h3"]):
            # get_text() removes the HTML tags and keeps only the words
            rows.append(("heading", heading.get_text(strip=True), ""))

        # Target some quotes directly (often span class="text") to make the extract richer
        for quote in soup.find_all("span", class_="text"):
            rows.append(("quote", quote.get_text(strip=True), ""))

        # Target hyperlinks and their destination URLs
        for link in soup.find_all("a", href=True):
            # Some links have no words, so use a placeholder
            link_text = link.get_text(strip=True) or "[No Text]"
            # Resolve relative URLs
            href = link["href"]
            if href.startswith("/"):
                href = url + href
            rows.append(("link", link_text, href))

        # Save findings to the CSV file
        csv_filename = "real_page_data.csv"
        with open(csv_filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            # First the column names, then one line for each finding
            writer.writerow(["type", "text", "url"])
            writer.writerows(rows)

        print(f"Successfully saved {len(rows)} rows to {csv_filename}!\n")

        # Display the first 15 rows of findings
        print(f"--- First 15 Saved Rows from {csv_filename} ---")
        # Open the file again to check what was written
        with open(csv_filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
            for line in lines[:16]:  # Header + 15 rows
                print(line.strip())
    else:
        print(f"Failed to retrieve page. Status code: {response.status_code}")

# Show the reason if anything above went wrong
except Exception as e:
    print(f"An error occurred while scraping the website: {e}")
