import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import os

class RainfallScraper:

    def __init__(self):
        self.url = "https://www.worldweatheronline.com/developer/api/docs/historical-weather-api.aspx"
        self.output_folder = "scraper/raw_data"

        if not os.path.exists(self.output_folder):
            os.makedirs(self.output_folder)

    def fetch_page(self):
        """Fetch HTML content with headers"""
        headers = {
            "User-Agent": "Mozilla/5.0"
        }
        response = requests.get(self.url, headers=headers)
        response.raise_for_status()
        return response.text

    def parse_table(self, html):
        """Extract first table found on the webpage"""
        soup = BeautifulSoup(html, "lxml")
        table = soup.find("table")

        if table is None:
            print("No table found on webpage.")
            return None

        rows = []
        for tr in table.find_all("tr"):
            cols = [td.get_text(strip=True) for td in tr.find_all(["td", "th"])]
            rows.append(cols)

        df = pd.DataFrame(rows)
        return df

    def save_data(self, df):
        """Save extracted data into CSV"""
        file_name = f"rainfall_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        file_path = os.path.join(self.output_folder, file_name)
        df.to_csv(file_path, index=False)
        print(f"Saved: {file_path}")

    def run(self):
        print("Fetching page...")
        html = self.fetch_page()

        print("Parsing table...")
        df = self.parse_table(html)

        if df is not None:
            print("Saving data...")
            self.save_data(df)
        else:
            print("Scraping failed.")

if __name__ == "__main__":
    scraper = RainfallScraper()
    scraper.run()
