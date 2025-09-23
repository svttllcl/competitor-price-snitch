def compare_prices(current, previous):
    previous_map = {item["name"]: item for item in previous}
    comparison = []

    for item in current:
        name = item.get("name")
        price = item.get("price")

        if name is None:
            continue

        if name not in previous_map:
            status = "new"
        else:
            old_price = previous_map[name].get("price")
            if old_price is None and price is not None:
                status = "changed"
            elif price != old_price:
                status = "changed"
            else:
                status = "unchanged"

        comparison.append({
            "name": name,
            "price": price,
            "status": status
        })

    return comparison