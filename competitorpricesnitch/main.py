from utils.scraper import scrape_competitor_prices
from utils.snapshot import load_previous_snapshot
from utils.comparer import compare_prices
from utils.exporter import export_report

import os
import csv

# === CONFIG ===
URL = "https://scrapeme.live/shop/"
SNAPSHOT_PATH = os.path.join("data", "snapshot.csv")
REPORT_PATH = os.path.join("data", "report.csv")

def main():
    print("[INFO] Starting competitor price tracking...")

    # Step 1: Scrape current prices
    current_data = scrape_competitor_prices(URL)

    # Step 2: Load previous snapshot
    previous_data = load_previous_snapshot(SNAPSHOT_PATH)

    # Step 3: Compare
    comparison = compare_prices(current_data, previous_data)

    # Step 4: Export report
    export_report(comparison, REPORT_PATH)

    # Step 5: Update snapshot
    try:
        with open(SNAPSHOT_PATH, mode="w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["name", "price"])
            writer.writeheader()
            for item in current_data:
                writer.writerow(item)
        print(f"[INFO] Snapshot updated at {SNAPSHOT_PATH}")
    except Exception as e:
        print(f"[ERROR] Failed to update snapshot: {e}")

if __name__ == "__main__":
    main()