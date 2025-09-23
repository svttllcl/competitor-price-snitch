# Architecture Overview — competitor-price-snitch

## Modules

- `scraper.py`: Extracts raw HTML or JSON from target URLs. Handles headers, retries, and basic anti-bot logic.
- `snapshot.py`: Saves current scrape to `snapshot.csv`. Includes timestamping and deduplication logic.
- `comparer.py`: Compares current snapshot to previous. Flags price changes, new entries, and removed items.
- `exporter.py`: Formats comparison results into `report.csv`. Future-ready for Google Sheets integration.
- `main.py`: Orchestrates the full flow. Can be run manually or scheduled via cron.

## Trade-offs

- No proxy rotation yet — vulnerable to IP bans on aggressive scraping.
- No headless browser support — dynamic JS-heavy sites may fail.
- Snapshot logic assumes consistent structure — fragile if site layout changes.
- CSV-based storage — simple, but not scalable for large datasets or multi-client use.

## Dirty Fixes

- Hardcoded delays and retries for rate-limited sites.
- Manual HTML parsing for inconsistent markup.
- Fallbacks for missing fields (e.g. price, currency, availability).

## Security Notes

- No secrets stored in code — `.env` recommended for credentials.
- No external logging — local-only for now.
- No user data processed — safe for freelance deployment.

## Scaling Ideas

- Replace CSV with SQLite or cloud DB (e.g. Firebase, Supabase)
- Add proxy pool and user-agent rotation
- Integrate with Google Sheets or Notion API
- Add alerting via email/Telegram
- Build config-driven scraping via YAML/JSON