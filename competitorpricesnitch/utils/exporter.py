import csv

def export_report(data, path):
    try:
        with open(path, mode="w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["name", "price", "status"])
            writer.writeheader()
            for item in data:
                writer.writerow(item)
        print(f"[INFO] Report exported to {path}")
    except Exception as e:
        print(f"[ERROR] Failed to export report: {e}")