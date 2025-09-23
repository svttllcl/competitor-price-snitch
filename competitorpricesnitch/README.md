# Competitor Price Snitch

Competitor Price Snitch is a Python automation tool for tracking competitor product prices from WooCommerce-based online stores. It scrapes product names and prices, compares them with a previous snapshot, and generates a CSV report showing changes.

---

## Features
- Scrapes product names and prices from a target store
- Compares current data with a previous snapshot
- Generates `report.csv` with product status:
  - `new` – product not found in previous snapshot
  - `changed` – price has changed
  - `unchanged` – price is the same
- Updates `snapshot.csv` for the next run

---

## Project Structure

competitorpricesnitch/
│
├── main.py
├── requirements.txt
├── README.md
├── /data/
│   ├── snapshot.csv
│   └── report.csv
└── /utils/
    ├── scraper.py
    ├── snapshot.py
    ├── comparer.py
    └── exporter.py

---

## Installation

1. Clone the repository:
   git clone https://github.com/<your-username>/competitorpricesnitch.git
   cd competitorpricesnitch

2. Install dependencies:
   pip install -r requirements.txt

---

## Usage

Run the script:
   python main.py

Example output:
   [INFO] Starting competitor price tracking...
   [INFO] Scraped 16 products from https://scrapeme.live/shop/
   [INFO] Report exported to data\report.csv
   [INFO] Snapshot updated at data\snapshot.csv

---

## Example CSV Output

snapshot.csv:
name,price  
Bulbasaur,9.99  
Ivysaur,12.99  
Venusaur,19.99  
...

report.csv:
name,price,status  
Bulbasaur,9.99,new  
Ivysaur,12.99,new  
Venusaur,19.99,new  
...

---

## Changing the Target Store

By default, the tool uses the demo site https://scrapeme.live/shop/, which currently has an expired SSL certificate. For demonstration purposes, SSL verification is disabled in `scraper.py` via the `skip_ssl_verify=True` parameter.

To change the target store:
1. Edit `main.py` and update:
   URL = "https://scrapeme.live/shop/"
   to another WooCommerce store URL.

2. If the new store has a different HTML structure, update the selectors in `scraper.py`.

---

## Technologies
- Python 3.x
- requests
- BeautifulSoup4

---

## License
MIT License – free to use and modify.

---

## Possible Extensions
- Fuzzy matching for product names
- Export to Google Sheets
- Email notifications with the report
- GUI version for non-technical users

## Use Cases

This tool is designed for small businesses, e-commerce managers, and freelancers who need to monitor competitor pricing across WooCommerce stores. Here are some practical applications:

- **Competitive Intelligence**: Track price changes of rival products and adjust your own pricing strategy.
- **Client Reporting**: Freelancers can generate automated CSV reports for clients showing competitor price trends.
- **Market Research**: Identify pricing gaps and opportunities in your niche by analyzing multiple stores.
- **Alert System Integration** *(future-ready)*: Connect with email or Slack to notify when a competitor drops prices below threshold.

The tool currently scrapes `scrapeme.live` (a public WooCommerce demo site). You can easily adapt it to real stores by changing the target URL and selectors.

