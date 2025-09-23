import csv

def load_previous_snapshot(path):
    try:
        with open(path, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            data = []
            for row in reader:
                name = row.get("name")
                price_str = row.get("price")
                try:
                    price = float(price_str) if price_str else None
                except ValueError:
                    price = None
                data.append({"name": name, "price": price})
            return data
    except FileNotFoundError:
        print(f"[WARN] Snapshot file not found at {path}. Starting fresh.")
        return []
    except Exception as e:
        print(f"[ERROR] Failed to load snapshot: {e}")
        return []